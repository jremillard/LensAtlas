# Endoscope objective, f/2.876, for an image sensor with 1.1 um pixels

- lens: US10437039B2/example-8
- source: US10437039B2
- example: Example 8, table 8 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.876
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

- Object at a distance of 12.6 from surface 1.
- Stop: surface 7.
- F-number 2.876 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.356 | 1.88815 / 40.52 |  |
| 2 | 0.714 | 0.3417 | air |  |
| 3 | infinity | 0.0282 | air |  |
| 4 | infinity | 0.1051 | air |  |
| 5 | infinity | 0.5529 | 1.85504 / 23.59 |  |
| 6 | -2.4207 | 0.5139 | air |  |
| 7 | infinity | 0.0306 | air | stop |
| 8 | infinity | 0.7138 | 1.73234 / 54.45 |  |
| 9 | -1.5001 | 0.0921 | air |  |
| 10 | 2.3004 | 0.7686 | 1.73234 / 54.45 |  |
| 11 | -0.9296 | 0.299 | 1.93429 / 18.74 |  |
| 12 | -2.8476 | 0.0537 | air |  |
| 13 | infinity | 0.3124 | 1.51564 / 74.74 | filter or cover glass |
| 14 | infinity | 0.1118 | air |  |
| 15 | infinity | 0.6309 | 1.51825 / 63.93 | filter or cover glass |
| 16 | infinity | 0.4334 | 1.61350 / 50.20 | filter or cover glass |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of lens group 1 of the patent, surfaces 1 to 6 |  | -1.815 | mm | 0.00726 | printed | table of the conditions, f_front |
| fg2 | focal length of lens group 2 of the patent, surfaces 9 to 12 |  | 1.211 | mm | 0.00484 | printed | table of the conditions, f_rear |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
