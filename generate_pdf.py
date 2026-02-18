from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        pass

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

    def chapter_title(self, title, level=1):
        if level == 1:
            self.set_font('Helvetica', 'B', 18)
            self.set_text_color(44, 62, 80)
        elif level == 2:
            self.set_font('Helvetica', 'B', 14)
            self.set_text_color(41, 128, 185)
        elif level == 3:
            self.set_font('Helvetica', 'B', 12)
            self.set_text_color(52, 73, 94)
        else:
            self.set_font('Helvetica', 'B', 11)
            self.set_text_color(127, 140, 141)

        self.multi_cell(0, 8, title)
        self.ln(3)
        self.set_text_color(0)

    def body_text(self, text):
        self.set_font('Helvetica', '', 10)
        self.multi_cell(0, 5, text)
        self.ln(2)

    def bold_text(self, text):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(192, 57, 43)
        self.multi_cell(0, 5, text)
        self.set_text_color(0)
        self.ln(2)

    def add_table(self, headers, data):
        self.set_font('Helvetica', 'B', 9)
        col_widths = [190 / len(headers)] * len(headers)

        # Header
        self.set_fill_color(52, 152, 219)
        self.set_text_color(255)
        for i, header in enumerate(headers):
            self.cell(col_widths[i], 7, header[:25], border=1, fill=True, align='C')
        self.ln()

        # Data
        self.set_font('Helvetica', '', 9)
        self.set_text_color(0)
        fill = False
        for row in data:
            if fill:
                self.set_fill_color(236, 240, 241)
            else:
                self.set_fill_color(255, 255, 255)
            for i, cell in enumerate(row):
                self.cell(col_widths[i], 6, str(cell)[:30], border=1, fill=True, align='L')
            self.ln()
            fill = not fill
        self.ln(3)


def generate_report():
    pdf = PDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Title
    pdf.set_font('Helvetica', 'B', 20)
    pdf.set_text_color(44, 62, 80)
    pdf.multi_cell(0, 10, 'Comparative Analysis of Bid Requests:\nBidmachine vs Fyber')
    pdf.ln(5)

    # Meta info
    pdf.set_font('Helvetica', '', 10)
    pdf.set_text_color(100)
    pdf.cell(0, 5, 'Analysis Date: 2026-02-18')
    pdf.ln()
    pdf.cell(0, 5, 'Data Files: BM.csv (Bidmachine), Fyber.csv')
    pdf.ln()
    pdf.set_font('Helvetica', 'I', 9)
    pdf.multi_cell(0, 5, 'Note: Both files contain only successful bids, filtered by bidder adx_bidmachine and advertiser temu.com.')
    pdf.ln(8)

    # Section 1
    pdf.chapter_title('1. BID REQUESTS ANALYSIS', 2)

    pdf.chapter_title('1.1. Data Structure', 3)
    pdf.add_table(
        ['Parameter', 'Bidmachine', 'Fyber'],
        [
            ['Number of records', '1000', '486'],
            ['Total columns', '317', '297'],
            ['rawRequest columns', '~160', '~150'],
            ['Common columns', '273', '273'],
            ['Unique columns', '44', '24'],
        ]
    )
    pdf.body_text('The overall structure is similar - both files use OpenRTB 2.x format with flattened JSON fields. Main differences are in extension fields.')

    pdf.chapter_title('1.2. Bidmachine Unique Fields (32)', 3)
    pdf.body_text('Bidmachine provides significantly more device signals:')
    pdf.add_table(
        ['Field', 'Description'],
        [
            ['device.ext.atts', 'App Tracking Transparency (iOS)'],
            ['device.ext.batterylevel', 'Battery level'],
            ['device.ext.charging', 'Charging status'],
            ['device.ext.darkmode', 'Dark mode enabled'],
            ['device.ext.jailbreak', 'Jailbreak status'],
            ['device.ppi / pxratio', 'Pixel density'],
            ['regs.ext.ccpa', 'CCPA compliance string'],
            ['imp.ext.skadn.version', 'SKAdNetwork version'],
        ]
    )

    pdf.chapter_title('1.3. Fyber Unique Fields (19)', 3)
    pdf.body_text('Fyber has different extensions, notably precise geolocation:')
    pdf.add_table(
        ['Field', 'Description'],
        [
            ['device.geo.lat/lon', 'Precise coordinates'],
            ['user.geo.lat/lon', 'User coordinates'],
            ['app.ext.fmwname', 'Framework name'],
            ['device.ipv6', 'IPv6 address'],
            ['user.ext.lastclicktype', 'Last click type'],
        ]
    )

    pdf.add_page()
    pdf.chapter_title('1.4. Key Field Comparison', 3)

    pdf.bold_text('Timeout (tmax) - CRITICAL DIFFERENCE')
    pdf.add_table(
        ['Metric', 'Bidmachine', 'Fyber'],
        [
            ['Min', '350 ms', '250 ms'],
            ['Max', '700 ms', '250 ms'],
            ['Median', '500 ms', '250 ms'],
        ]
    )
    pdf.body_text('Fyber gives bidders half the time to respond, which may affect bid rate.')

    pdf.bold_text('IFA (Advertising Identifier)')
    pdf.add_table(
        ['Metric', 'Bidmachine', 'Fyber'],
        [
            ['Empty/missing IFA', '16.3%', '0%'],
            ['Valid IFA', '83.7%', '100%'],
        ]
    )
    pdf.body_text('Fyber always provides valid IFA - better for targeting.')

    pdf.bold_text('GDPR (regs.ext.gdpr)')
    pdf.add_table(
        ['Metric', 'Bidmachine', 'Fyber'],
        [
            ['GDPR = 1 (applies)', 'Median = 1', 'Median = 0'],
        ]
    )
    pdf.body_text('Bidmachine more frequently indicates GDPR=1, restricting data usage.')

    pdf.bold_text('Bidfloor (imp.bidfloor)')
    pdf.add_table(
        ['Metric', 'Bidmachine', 'Fyber'],
        [
            ['Min', '$0.003', '$0.016'],
            ['Max', '$145.10', '$75.21'],
            ['Median', '$2.86', '$1.58'],
        ]
    )
    pdf.body_text('Bidmachine sets 81% higher floor prices.')

    pdf.bold_text('Video Parameters')
    pdf.add_table(
        ['Parameter', 'Bidmachine', 'Fyber'],
        [
            ['minduration', '5 sec', '1 sec'],
            ['maxduration', '60-120 sec', '30-120 sec'],
            ['protocols', '1-16 (all)', '2,3,5,6,7,8'],
            ['mimes', '5 formats', '2 formats'],
        ]
    )

    pdf.bold_text('OS Distribution')
    pdf.add_table(
        ['OS', 'Bidmachine', 'Fyber'],
        [
            ['Android', '76.1%', '93.8%'],
            ['iOS', '23.9%', '6.2%'],
        ]
    )

    pdf.bold_text('Connection Type')
    pdf.add_table(
        ['Type', 'Bidmachine', 'Fyber'],
        [
            ['WiFi', '70.9%', '69.3%'],
            ['4G', '21.8%', '15.6%'],
            ['5G', '0.2%', '10.3%'],
        ]
    )

    # Section 2
    pdf.add_page()
    pdf.chapter_title('2. BID RESPONSES ANALYSIS', 2)

    pdf.chapter_title('2.1. Data Structure', 3)
    pdf.body_text('Bid response structure is identical in both cases (12 columns each).')

    pdf.chapter_title('2.2. Bid Prices (CPM)', 3)
    pdf.add_table(
        ['Metric', 'Bidmachine', 'Fyber', 'Difference'],
        [
            ['Min', '$0.003', '$0.044', ''],
            ['Max', '$150.00', '$622.67', ''],
            ['Mean', '$7.69', '$12.86', '+67%'],
            ['Median', '$3.17', '$4.01', '+26%'],
        ]
    )
    pdf.bold_text('Fyber receives higher bid prices from the bidder.')

    pdf.chapter_title('2.3. Price Distribution', 3)
    pdf.add_table(
        ['Range', 'Bidmachine', 'Fyber'],
        [
            ['<= $1', '20.7%', '7.0%'],
            ['<= $5', '63.3%', '55.8%'],
            ['<= $10', '82.0%', '74.9%'],
            ['<= $20', '91.0%', '87.4%'],
        ]
    )

    pdf.chapter_title('2.4. Margin Above Bidfloor', 3)
    pdf.add_table(
        ['Metric', 'Bidmachine', 'Fyber'],
        [
            ['Bids above floor', '95.7%', '100%'],
            ['Avg margin', '$1.16', '$10.06'],
        ]
    )
    pdf.bold_text('Fyber receives 8.7x higher margin above bidfloor.')

    pdf.chapter_title('2.5. Prices by OS', 3)
    pdf.add_table(
        ['OS', 'Bidmachine', 'Fyber', 'Difference'],
        [
            ['Android', '$8.44', '$13.28', '+57%'],
            ['iOS', '$5.31', '$6.36', '+20%'],
        ]
    )

    pdf.chapter_title('2.6. Prices by Country', 3)
    pdf.add_table(
        ['Country', 'Bidmachine', 'Fyber', 'Difference'],
        [
            ['DEU', '$9.68', '$92.69', '+858%'],
            ['FRA', '$6.62', '$10.75', '+62%'],
            ['GBR', '$9.02', '$12.27', '+36%'],
            ['SAU', '$6.69', '$6.23', '-7%'],
            ['ISR', '$17.35', '$13.54', '-22%'],
        ]
    )

    # Section 3
    pdf.add_page()
    pdf.chapter_title('3. CONCLUSION', 2)

    pdf.chapter_title('3.1. Key Bid Request Differences', 3)
    pdf.add_table(
        ['Aspect', 'Bidmachine', 'Fyber', 'Impact'],
        [
            ['Timeout', '500 ms', '250 ms', 'Fyber less time'],
            ['IFA availability', '83.7%', '100%', 'Fyber better targeting'],
            ['Geolocation', 'Country/city', '+ coordinates', 'Fyber geo-targeting'],
            ['GDPR flag', 'Often = 1', 'Often = 0', 'BM restricted'],
            ['Bidfloor', '$2.86 median', '$1.58 median', 'BM higher floors'],
            ['Device signals', '20+ fields', 'Basic + geo', 'BM more data'],
        ]
    )

    pdf.chapter_title('3.2. Key Bid Response Differences', 3)
    pdf.add_table(
        ['Aspect', 'Bidmachine', 'Fyber', 'Conclusion'],
        [
            ['Median price', '$3.17', '$4.01', 'Fyber +26%'],
            ['Mean price', '$7.69', '$12.86', 'Fyber +67%'],
            ['Margin above floor', '$1.16', '$10.06', 'Fyber +767%'],
            ['Android CPM', '$8.44', '$13.28', 'Fyber +57%'],
        ]
    )

    pdf.chapter_title('3.3. Results Paradox', 3)
    pdf.bold_text('Fyber receives higher bid prices despite:')
    pdf.body_text('- Shorter timeout (250 ms vs 500 ms)')
    pdf.body_text('- Fewer supported video formats')
    pdf.body_text('- Limited protocols')

    pdf.ln(3)
    pdf.bold_text('Possible reasons:')
    pdf.body_text('1. 100% IFA availability - better user identification')
    pdf.body_text('2. Precise geolocation (lat/lon) - district-level targeting')
    pdf.body_text('3. Lower GDPR flag - fewer legal restrictions')
    pdf.body_text('4. Lower bidfloor - more room for bidders')
    pdf.body_text('5. Geographic mix - higher ISR/Middle East share with high CPM')
    pdf.body_text('6. Higher 5G share - correlates with premium audience')

    pdf.chapter_title('3.4. Recommendations', 3)
    pdf.bold_text('For Bidmachine:')
    pdf.body_text('1. Increase IFA fill rate to 100%')
    pdf.body_text('2. Add precise coordinates (device.geo.lat/lon)')
    pdf.body_text('3. Review bidfloor strategy - may be too high')
    pdf.body_text('4. Optimize GDPR consent flow')

    pdf.ln(2)
    pdf.bold_text('For Fyber:')
    pdf.body_text('1. Increase tmax to 400-500 ms')
    pdf.body_text('2. Expand video format support')
    pdf.body_text('3. Add device.ext signals like Bidmachine')

    pdf.chapter_title('3.5. Analysis Limitations', 3)
    pdf.body_text('1. Data filtered by one bidder and advertiser')
    pdf.body_text('2. Files contain only successful bids, actual bid rate unknown')
    pdf.body_text('3. Sample size difference (1000 vs 486)')
    pdf.body_text('4. Time period coverage unknown')
    pdf.body_text('5. Correlation does not imply causation')

    pdf.ln(10)
    pdf.set_font('Helvetica', 'I', 9)
    pdf.set_text_color(128)
    pdf.cell(0, 5, 'Report generated automatically based on analysis of BM.csv and Fyber.csv files', align='C')

    pdf.output('analysis_report_en.pdf')
    print('PDF created successfully: analysis_report_en.pdf')


if __name__ == '__main__':
    generate_report()
