# Endoscope objective, f/3.747, for an image sensor with 3 um pixels

- lens: US10437039B2/reference-example
- source: US10437039B2
- example: Reference example, table 14 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 3.747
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

- Object at a distance of 10.1 from surface 1.
- Stop: surface 6.
- F-number 3.747 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2921 | 1.88815 / 40.52 |  |
| 2 | 0.4513 | 0.2019 | air |  |
| 3 | infinity | 0.0303 | air |  |
| 4 | infinity | 0.4039 | 1.93429 / 18.74 |  |
| 5 | -11.3414 | 0.2873 | air |  |
| 6 | infinity | 0.0303 | air | stop |
| 7 | infinity | 0.6838 | 1.88815 / 40.52 |  |
| 8 | -1.0626 | 0.1111 | air |  |
| 9 | 3.3235 | 0.6563 | 1.73234 / 54.45 |  |
| 10 | -0.7418 | 0.24 | 1.93429 / 18.74 |  |
| 11 | -2.1541 | 0.1353 | air |  |
| 12 | infinity | 0.3474 | 1.51564 / 74.74 | filter or cover glass |
| 13 | infinity | 0.1857 | air |  |
| 14 | infinity | 0.8321 | 1.51825 / 63.93 | filter or cover glass |
| 15 | infinity | 0.4039 | 1.61350 / 50.20 | filter or cover glass |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of lens group 1 of the patent, surfaces 1 to 5 |  | -0.551 | mm | 0.0022 | printed | table of the conditions, f_front |
| fg2 | focal length of lens group 2 of the patent, surfaces 8 to 11 |  | 0.934 | mm | 0.00374 | printed | table of the conditions, f_rear |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
