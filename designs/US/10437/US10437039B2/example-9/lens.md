# Endoscope objective, f/2.964, for an image sensor with 1.2 um pixels

- lens: US10437039B2/example-9
- source: US10437039B2
- example: Example 9, table 9 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.964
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

- Object at a distance of 12.8 from surface 1.
- Stop: surface 7.
- F-number 2.964 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3619 | 1.88815 / 40.52 |  |
| 2 | 0.7055 | 0.3474 | air |  |
| 3 | infinity | 0.0247 | air |  |
| 4 | infinity | 0.0989 | air |  |
| 5 | infinity | 0.579 | 1.93429 / 18.74 |  |
| 6 | -2.7804 | 0.4289 | air |  |
| 7 | infinity | 0.0277 | air | stop |
| 8 | infinity | 0.6612 | 1.75844 / 52.08 |  |
| 9 | -1.3431 | 0.1689 | air |  |
| 10 | 2.5961 | 0.7415 | 1.73234 / 54.45 |  |
| 11 | -0.8733 | 0.304 | 1.93429 / 18.74 |  |
| 12 | -2.8952 | 0.0542 | air |  |
| 13 | infinity | 0.3404 | 1.51564 / 74.74 | filter or cover glass |
| 14 | infinity | 0.1137 | air |  |
| 15 | infinity | 0.5258 | 1.51825 / 63.93 | filter or cover glass |
| 16 | infinity | 0.4406 | 1.61350 / 50.20 | filter or cover glass |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of lens group 1 of the patent, surfaces 1 to 6 |  | -1.675 | mm | 0.0067 | printed | table of the conditions, f_front |
| fg2 | focal length of lens group 2 of the patent, surfaces 9 to 12 |  | 1.197 | mm | 0.00479 | printed | table of the conditions, f_rear |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
