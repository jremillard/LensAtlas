# Endoscope objective, f/3.139, for an image sensor with 1.3 um pixels

- lens: US10437039B2/example-15
- source: US10437039B2
- example: Example 15, table 16 in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 3.139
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

- Object at a distance of 11 from surface 1.
- Stop: surface 4.
- F-number 3.139 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.257 | 1.77066 / 70.28 |  |
| 2 | 0.6712 | 0.2707 | air |  |
| 3 | infinity | 0.7787 | air |  |
| 4 | infinity | 0.0386 | air | stop |
| 5 | infinity | 0.0608 | air |  |
| 6 | 3.3921 | 0.7843 | 1.82017 / 46.37 |  |
| 7 | -1.2646 | 0.0529 | air |  |
| 8 | 1.9843 | 0.6783 | 1.59143 / 60.88 |  |
| 9 | -0.7167 | 0.2839 | 1.93429 / 18.74 |  |
| 10 | -2.487 | 0.096 | air |  |
| 11 | infinity | 0.27 | 1.51965 / 74.73 | filter or cover glass |
| 12 | infinity | 0.106 | air |  |
| 13 | infinity | 0.5524 | 1.51825 / 63.93 | filter or cover glass |
| 14 | infinity | 0.4358 | 1.61350 / 50.20 | filter or cover glass |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of lens group 1 of the patent, surfaces 1 to 2 |  | -0.871 | mm | 0.00348 | printed | table of the conditions, f_front |
| fg2 | focal length of lens group 2 of the patent, surfaces 6 to 10 |  | 1.013 | mm | 0.00405 | printed | table of the conditions, f_rear |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
