# Endoscope objective, f/2.959, for an image sensor with 1.2 um pixels

- lens: US10437039B2/example-4
- source: US10437039B2
- example: Example 4, table 4 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.959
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

- Object at a distance of 11.4 from surface 1.
- Stop: surface 7.
- F-number 2.959 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3214 | 1.88815 / 40.52 |  |
| 2 | 0.6221 | 0.3086 | air |  |
| 3 | infinity | 0.0263 | air |  |
| 4 | infinity | 0.0988 | air |  |
| 5 | infinity | 0.5143 | 1.93429 / 18.74 |  |
| 6 | -3.7203 | 0.4759 | air |  |
| 7 | infinity | 0.0351 | air | stop |
| 8 | infinity | 0.599 | 1.83932 / 36.92 |  |
| 9 | -1.4429 | 0.1082 | air |  |
| 10 | 2.2333 | 0.7753 | 1.73234 / 54.45 |  |
| 11 | -0.7872 | 0.27 | 1.93429 / 18.74 |  |
| 12 | -2.5714 | 0.1249 | air |  |
| 13 | infinity | 0.3144 | 1.51564 / 74.74 | filter or cover glass |
| 14 | infinity | 0.1128 | air |  |
| 15 | infinity | 0.6021 | 1.51825 / 63.93 | filter or cover glass |
| 16 | infinity | 0.3913 | 1.61350 / 50.20 | filter or cover glass |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of lens group 1 of the patent, surfaces 1 to 6 |  | -1.08 | mm | 0.00432 | printed | table of the conditions, f_front |
| fg2 | focal length of lens group 2 of the patent, surfaces 9 to 12 |  | 1.101 | mm | 0.0044 | printed | table of the conditions, f_rear |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
