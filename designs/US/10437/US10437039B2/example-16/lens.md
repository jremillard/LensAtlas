# Endoscope zoom objective, f/3.084, for an image sensor with 1.2 um pixels

- lens: US10437039B2/example-16
- source: US10437039B2
- example: Example 16, tables 17 and 18 in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- f_number: 3.084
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

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- F-number 3.084 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d4 | d6 |
|---|---|---|---|
| 1 | 15 | 0.1034 | 0.4308 |
| 2 | 4.5 | 0.3034 | 0.2308 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1988 | 1.81991 / 44.11 |  |
| 2 | 0.6146 | 0.5879 | air |  |
| 3 | -0.8499 | 0.2505 | 1.88815 / 40.52 |  |
| 4 | -0.8981 | d4 | air |  |
| 5 | 1.1431 | 0.3963 | 1.50349 / 56.12 |  |
| 6 | 1.5007 | d6 | air |  |
| 7 | infinity | 0.0172 | air | stop |
| 8 | 1.6872 | 0.5945 | 1.48915 / 70.04 |  |
| 9 | -1.5507 | 0.4255 | air |  |
| 10 | 1.5626 | 0.5825 | 1.48915 / 70.04 |  |
| 11 | -0.8444 | 0.1505 | 1.93429 / 18.74 |  |
| 12 | -1.8193 | 0.25 | air |  |
| 13 | infinity | 0.3271 | 1.51965 / 74.73 | filter or cover glass |
| 14 | infinity | 0.1 | air |  |
| 15 | infinity | 0.3982 | 1.51825 / 63.93 | filter or cover glass |
| 16 | infinity | 0.4291 | 1.61350 / 50.20 | filter or cover glass |

Materials are index at the e line (546.1 nm) / Abbe number at the e line.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fg1 | focal length of lens group 1 of the patent, surfaces 1 to 6 | position 1 | -1.297 | mm | 0.00519 | printed | table of the conditions, f_front |
| fg2 | focal length of lens group 2 of the patent, surfaces 8 to 12 | position 1 | 1.348 | mm | 0.00539 | printed | table of the conditions, f_rear |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 4 is printed as 0.8981 in the table of the wide-angle end and as -0.8981 in
  that of the telephoto end. Only -0.8981 gives the printed focal lengths of the two groups and an
  image at the printed place.
- The table was read by an AI from the text of the patent and traced before it was taken.
