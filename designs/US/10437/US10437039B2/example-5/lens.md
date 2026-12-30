# Endoscope objective, f/2.896, for an image sensor with 1.1 um pixels

- lens: US10437039B2/example-5
- source: US10437039B2
- example: Example 5, table 5 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.896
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

- Object at a distance of 10.7 from surface 1.
- Stop: surface 7.
- F-number 2.896 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2619 | 1.88815 / 40.52 |  |
| 2 | 0.5208 | 0.2514 | air |  |
| 3 | infinity | 0.0215 | air |  |
| 4 | infinity | 0.1301 | air |  |
| 5 | infinity | 0.419 | 1.93429 / 18.74 |  |
| 6 | -2.4059 | 0.3677 | air |  |
| 7 | infinity | 0.0286 | air | stop |
| 8 | infinity | 0.4874 | 1.75844 / 52.08 |  |
| 9 | -1.1614 | 0.0895 | air |  |
| 10 | 1.7737 | 0.6027 | 1.73234 / 54.45 |  |
| 11 | -0.6788 | 0.22 | 1.93429 / 18.74 |  |
| 12 | -2.0952 | 0.072 | air |  |
| 13 | infinity | 0.2562 | 1.51564 / 74.74 | filter or cover glass |
| 14 | infinity | 0.0919 | air |  |
| 15 | infinity | 0.4906 | 1.51825 / 63.93 | filter or cover glass |
| 16 | infinity | 0.3189 | 1.61350 / 50.20 | filter or cover glass |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of lens group 1 of the patent, surfaces 1 to 6 |  | -1.103 | mm | 0.00441 | printed | table of the conditions, f_front |
| fg2 | focal length of lens group 2 of the patent, surfaces 9 to 12 |  | 0.923 | mm | 0.00369 | printed | table of the conditions, f_rear |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
