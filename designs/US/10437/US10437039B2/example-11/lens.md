# Endoscope objective, f/3.626, for an image sensor with 2.5 um pixels

- lens: US10437039B2/example-11
- source: US10437039B2
- example: Example 11, table 11 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 3.626
- wavelength_um: 0.546074
- reading: AI

## Description

An objective for the tip of a thin medical endoscope by Olympus, glued to its image sensor. The
filter and the cover glass of the sensor are part of the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.074 nm.

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 6.
- F-number 3.626 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2515 | 1.77066 / 70.28 |  |
| 2 | 0.5345 | 0.2641 | air |  |
| 3 | infinity | 0.0377 | air |  |
| 4 | infinity | 0.4401 | 1.88815 / 40.52 |  |
| 5 | -5.7202 | 0.4457 | air |  |
| 6 | infinity | 0.0377 | air | stop |
| 7 | infinity | 0.5659 | 1.82017 / 46.37 |  |
| 8 | -1.1066 | 0.1635 | air |  |
| 9 | 1.9954 | 0.6916 | 1.69979 / 55.31 |  |
| 10 | -0.9053 | 0.2767 | 1.93429 / 18.74 |  |
| 11 | -3.8581 | 0.1652 | air |  |
| 12 | infinity | 0.3065 | 1.51564 / 74.74 | filter or cover glass |
| 13 | infinity | 0.042 | air |  |
| 14 | infinity | 0.503 | 1.51825 / 63.93 | filter or cover glass |
| 15 | infinity | 0.4687 | 1.61350 / 49.91 | filter or cover glass |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of lens group 1 of the patent, surfaces 1 to 5 |  | -0.857 | mm | 0.00343 | printed | table of the conditions, f_front |
| fg2 | focal length of lens group 2 of the patent, surfaces 8 to 11 |  | 0.991 | mm | 0.00396 | printed | table of the conditions, f_rear |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
