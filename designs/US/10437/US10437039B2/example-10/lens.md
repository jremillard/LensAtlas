# Endoscope objective, f/3.441, for an image sensor with 1.6 um pixels

- lens: US10437039B2/example-10
- source: US10437039B2
- example: Example 10, table 10 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 3.441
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

- Object at a distance of 16.8 from surface 1.
- Stop: surface 7.
- F-number 3.441 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3701 | 1.88815 / 40.52 |  |
| 2 | 0.8068 | 0.3683 | air |  |
| 3 | infinity | 0.0276 | air |  |
| 4 | infinity | 0.046 | air |  |
| 5 | -9.208 | 0.704 | 1.85504 / 23.59 |  |
| 6 | -4.3114 | 0.5609 | air |  |
| 7 | infinity | 0.0555 | air | stop |
| 8 | infinity | 0.0925 | air |  |
| 9 | 8.7429 | 1.1683 | 1.83932 / 36.92 |  |
| 10 | -1.9192 | 0.0488 | air |  |
| 11 | 4.0232 | 1.151 | 1.69979 / 55.31 |  |
| 12 | -1.1626 | 0.3996 | 1.93429 / 18.74 |  |
| 13 | -5.5974 | 0.3272 | air |  |
| 14 | infinity | 0.4906 | 1.51564 / 74.74 | filter or cover glass |
| 15 | infinity | 0.3062 | air |  |
| 16 | infinity | 0.7083 | 1.51825 / 63.93 | filter or cover glass |
| 17 | infinity | 0.6524 | 1.61350 / 50.20 | filter or cover glass |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of lens group 1 of the patent, surfaces 1 to 6 |  | -1.175 | mm | 0.0047 | printed | table of the conditions, f_front |
| fg2 | focal length of lens group 2 of the patent, surfaces 9 to 13 |  | 1.588 | mm | 0.00635 | printed | table of the conditions, f_rear |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
