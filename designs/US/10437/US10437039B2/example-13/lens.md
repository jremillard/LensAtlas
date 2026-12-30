# Endoscope objective, f/3.049, for an image sensor with 1.2 um pixels

- lens: US10437039B2/example-13
- source: US10437039B2
- example: Example 13, table 13 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 3.049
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

- Object at a distance of 12.7 from surface 1.
- Stop: surface 7.
- F-number 3.049 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3589 | 1.88815 / 40.52 |  |
| 2 | 0.6676 | 0.3596 | air |  |
| 3 | infinity | 0.0431 | air |  |
| 4 | infinity | 0.5975 | air |  |
| 5 | 56.6651 | 0.5606 | 1.88815 / 40.52 |  |
| 6 | -2.1468 | 0.1961 | air |  |
| 7 | infinity | 0.0405 | air | stop |
| 8 | infinity | 0.7367 | 1.83932 / 36.92 |  |
| 9 | -2.2285 | 0.158 | air |  |
| 10 | 3.4892 | 0.8614 | 1.73234 / 54.45 |  |
| 11 | -0.8879 | 0.3015 | 1.93429 / 18.74 |  |
| 12 | -3.0066 | 0.1233 | air |  |
| 13 | infinity | 0.3511 | 1.51564 / 74.74 | filter or cover glass |
| 14 | infinity | 0.1183 | air |  |
| 15 | infinity | 0.6556 | 1.51825 / 63.93 | filter or cover glass |
| 16 | infinity | 0.437 | 1.61350 / 50.20 | filter or cover glass |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of lens group 1 of the patent, surfaces 1 to 2 |  | -0.752 | mm | 0.00301 | printed | table of the conditions, f_front |
| fg2 | focal length of lens group 2 of the patent, surfaces 5 to 12 |  | 1.239 | mm | 0.00496 | printed | table of the conditions, f_rear |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
