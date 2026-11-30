#!/usr/bin/env python3
"""Printable habit tracker PDF for /habit-tracker-template ("habit tracker printable", "habit tracker pdf").

    python3 -m venv /tmp/ss-venv && /tmp/ss-venv/bin/pip install "reportlab==4.2.5"
    /tmp/ss-venv/bin/python scripts/make-printable.py

Writes public/templates/self-streak-habit-tracker-2027-printable.pdf: one A4 landscape page per month of 2027
(real dates, weekday letters, weekends shaded, days a month doesn't have crossed out), then one undated page
to print for any month. 12 habit rows, a Done column and a day-score row, the same layout as the Excel template.
"""
import calendar
import os
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas

YEAR = 2027
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public', 'templates', f'self-streak-habit-tracker-{YEAR}-printable.pdf')
INK, LIME, LINE, SHADE, GREY, NOPE = HexColor('#10120A'), HexColor('#D7F64A'), HexColor('#C9CBD1'), HexColor('#F1F2F4'), HexColor('#6B7280'), HexColor('#DCDDE1')
W, H = landscape(A4)
M = 28                       # page margin, points
NAME_W, DONE_W, ROWS = 150, 40, 12
DAY_W = (W - 2 * M - NAME_W - DONE_W) / 31
ROW_H, HEAD_H = 30, 30
LETTERS = 'MTWTFSS'

def month_page(c, title, year=None, month=None):
    n = calendar.monthrange(year, month)[1] if year else 31
    c.setFillColor(INK); c.setFont('Helvetica-Bold', 22); c.drawString(M, H - M - 18, title)
    c.setFont('Helvetica', 9); c.setFillColor(GREY)
    c.drawRightString(W - M, H - M - 8, 'Write one habit per row. Tick or colour the box each day you do it.')
    c.drawRightString(W - M, H - M - 20, 'Done = boxes ticked. Day score (bottom row) = habits done that day.')
    top = H - M - 44
    x0 = M + NAME_W
    # header row
    c.setFillColor(INK); c.rect(M, top - HEAD_H, W - 2 * M, HEAD_H, stroke=0, fill=1)
    c.setFillColor(white); c.setFont('Helvetica-Bold', 10); c.drawString(M + 8, top - 19, 'Habit')
    c.drawCentredString(x0 + 31 * DAY_W + DONE_W / 2, top - 19, 'Done')
    for d in range(1, 32):
        cx = x0 + (d - 1) * DAY_W + DAY_W / 2
        c.setFont('Helvetica-Bold', 9); c.drawCentredString(cx, top - 13, str(d))
        if year and d <= n:
            c.setFont('Helvetica', 7); c.drawCentredString(cx, top - 24, LETTERS[calendar.weekday(year, month, d)])
    body_top = top - HEAD_H
    total_rows = ROWS + 1    # habits + day score
    for r in range(total_rows):
        y = body_top - (r + 1) * ROW_H
        for d in range(1, 32):
            x = x0 + (d - 1) * DAY_W
            if d > n:
                c.setFillColor(NOPE); c.rect(x, y, DAY_W, ROW_H, stroke=0, fill=1)
            elif year and calendar.weekday(year, month, d) >= 5:
                c.setFillColor(SHADE); c.rect(x, y, DAY_W, ROW_H, stroke=0, fill=1)
    score_y = body_top - total_rows * ROW_H
    c.setFillColor(LIME); c.rect(M, score_y, NAME_W, ROW_H, stroke=0, fill=1)
    c.setFillColor(INK); c.setFont('Helvetica-Bold', 9); c.drawString(M + 8, score_y + 11, 'Day score (habits done)')
    c.setFont('Helvetica', 8); c.setFillColor(GREY)
    for r in range(ROWS):
        c.drawString(M + 6, body_top - (r + 1) * ROW_H + 4, f'{r + 1}')
    # grid
    c.setStrokeColor(LINE); c.setLineWidth(0.6)
    bottom = score_y
    for r in range(total_rows + 1):
        y = body_top - r * ROW_H
        c.line(M, y, W - M, y)
    c.line(M, top, M, bottom); c.line(W - M, top, W - M, bottom)
    for d in range(32):
        x = x0 + d * DAY_W
        c.line(x, body_top, x, bottom)
    c.setStrokeColor(INK); c.setLineWidth(1.2); c.line(M, score_y + ROW_H, W - M, score_y + ROW_H)
    # notes + footer
    c.setFillColor(INK); c.setFont('Helvetica-Bold', 10); c.drawString(M, bottom - 22, 'Best streak this month:')
    c.drawString(M + 260, bottom - 22, 'What helped:')
    c.drawString(M + 520, bottom - 22, 'Change next month:')
    c.setStrokeColor(LINE); c.setLineWidth(0.6)
    for xs, xe in ((M + 128, M + 240), (M + 330, M + 500), (M + 625, W - M)):
        c.line(xs, bottom - 24, xe, bottom - 24)
    c.setFillColor(GREY); c.setFont('Helvetica', 8)
    c.drawString(M, 16, 'Free printable from selfstreak.com/habit-tracker-template. Editable Excel / Google Sheets version on the same page.')
    c.drawRightString(W - M, 16, 'Want a reminder at the right time and streaks that count themselves? Self Streak app, free for 7 days.')
    c.showPage()

def main():
    c = canvas.Canvas(OUT, pagesize=(W, H), invariant=1)
    c.setTitle(f'Printable habit tracker {YEAR} (Self Streak)'); c.setAuthor('Self Streak'); c.setSubject('Monthly habit tracker, 12 habits, A4 landscape')
    for m in range(1, 13):
        month_page(c, f'{calendar.month_name[m]} {YEAR}  ·  Habit tracker', YEAR, m)
    month_page(c, 'Month: ______________  ·  Habit tracker')
    c.save()
    print('wrote', os.path.relpath(OUT))

if __name__ == '__main__':
    main()
