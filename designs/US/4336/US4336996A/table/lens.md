# Zoom lens for optical printers and caption stands, magnification 0.25 to 1, sixteen elements

- lens: US4336996A/table
- source: US4336996A
- example: Table in the text, FIG. 6
- type: reproduction lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for copying film in a trick machine. The film, the lens and the camera stand still, and only
the two groups that are coupled together move to change the size of the picture between 1:1 and a
quarter. Turned round it enlarges up to 4 times.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d7 | d13 | d22 |
|---|---|---|---|---|
| 1 | 398.55 | 2.361 | 90.266 | 3.845 |
| 2 | 355.05 | 45.861 | 46.766 | 47.345 |
| 3 | 311.55 | 89.361 | 3.266 | 90.845 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.6965 / 36.5 |  |
| 2 | 103 | 6 | 1.697 / 56 |  |
| 3 | -202.4481 | 0.1 | air |  |
| 4 | 109 | 5.5 | 1.697 / 56 |  |
| 5 | -184 | 0.05 | air |  |
| 6 | -175.8 | 3 | 1.6965 / 36.5 |  |
| 7 | 264.6 | d7 | air |  |
| 8 | -102.27 | 2 | 1.4645 / 65.7 |  |
| 9 | 83.83 | 3.5 | 1.74 / 28.1 |  |
| 10 | 163.92 | 1.5 | air |  |
| 11 | -200.32 | 2 | 1.4645 / 65.7 |  |
| 12 | 59.82 | 3.5 | 1.74 / 28.1 |  |
| 13 | 91.8607 | d13 | air |  |
| 14 | 1991.4 | 3 | 1.613099 / 44.4 |  |
| 15 | 200 | 6 | 1.60875 / 59 |  |
| 16 | -185.8 | 0.1 | air |  |
| 17 | -212.8 | 5 | 1.60875 / 59 |  |
| 18 | -91.9756 | 0.1 | air |  |
| 19 | infinity | 6 | 1.60875 / 59 |  |
| 20 | -65 | 3 | 1.613099 / 44.4 |  |
| 21 | 65 | 6 | 1.60875 / 59 |  |
| 22 | infinity | d22 | air |  |
| 23 | 93.22 | 7 | 1.6035 / 64 |  |
| 24 | -135.83 | 0.5 | air |  |
| 25 | -114.63 | 3 | 1.613099 / 44.4 |  |
| 26 | 242.8 | 141.53 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.25 |  | 0.004 | printed | text, reduction 0.25 |
| magnification_3 | magnification | position 3 | -1 |  | 0.03 | printed | text, 1:1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table holds for the middle position (position 2). The object distance there is printed as
  355.05 mm and the image distance as 141.5 mm; the table gives exactly this with a magnification of
  -0.503.
- The first and the third group are coupled and move by 43.5 mm to each side. The end positions are
  calculated from this. The text gives a reduction from 1 to 0.25; the table gives 0.251 and 1.007.
- Claim 1 repeats the table with the last distance 121.53 instead of 141.53. That is a misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
