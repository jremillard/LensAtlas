# Endoscope objective, f/2.758, for an image sensor with 1.3 um pixels

- lens: US10437039B2/example-7
- source: US10437039B2
- example: Example 7, table 7 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.758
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

- Object at a distance of 12.4 from surface 1.
- Stop: surface 7.
- F-number 2.758 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3494 | 1.88815 / 40.52 |  |
| 2 | 0.6952 | 0.3354 | air |  |
| 3 | infinity | 0.0382 | air |  |
| 4 | infinity | 0.0954 | air |  |
| 5 | infinity | 0.559 | 1.93429 / 18.74 |  |
| 6 | -2.798 | 0.5118 | air |  |
| 7 | infinity | 0.0286 | air | stop |
| 8 | infinity | 0 | air |  |
| 9 | infinity | 0.6886 | 1.75844 / 52.08 |  |
| 10 | -1.5044 | 0.0948 | air |  |
| 11 | 2.287 | 0.7717 | 1.73234 / 54.45 |  |
| 12 | -0.9201 | 0.2935 | 1.93429 / 18.74 |  |
| 13 | -2.7952 | 0.0724 | air |  |
| 14 | infinity | 0.3186 | 1.51564 / 74.74 | filter or cover glass |
| 15 | infinity | 0.1098 | air |  |
| 16 | infinity | 0.6113 | 1.51825 / 63.93 | filter or cover glass |
| 17 | infinity | 0.4254 | 1.61350 / 50.20 | filter or cover glass |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of lens group 1 of the patent, surfaces 1 to 6 |  | -1.612 | mm | 0.00645 | printed | table of the conditions, f_front |
| fg2 | focal length of lens group 2 of the patent, surfaces 10 to 13 |  | 1.187 | mm | 0.00475 | printed | table of the conditions, f_rear |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
