# Camera lens, 13 elements, 17.34 mm, f/2.8

- lens: US4116536A/table-i
- source: US4116536A
- example: Table I in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.34
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Wide angle lens". It has 13 elements with
spherical surfaces only. The focal length is 17.34 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.75 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.166 | 2.3 | 1.804 / 46.5 | element 1 |
| 2 | 20.917 | 6.27 | air |  |
| 3 | 44.249 | 2.2 | 1.804 / 46.5 | element 2 |
| 4 | 22.445 | 7.87 | air |  |
| 5 | 44.082 | 6.21 | 1.834 / 37.3 | element 3 |
| 6 | -92.683 | 0.1 | air |  |
| 7 | 29.496 | 1.5 | 1.62 / 60.3 | element 4 |
| 8 | 11.914 | 3.51 | air |  |
| 9 | 101.696 | 1.2 | 1.804 / 46.5 | element 5 |
| 10 | 15.113 | 13.2 | 1.487 / 70.4 | element 6 |
| 11 | -15.113 | 1.51 | air |  |
| 12 | -20.223 | 1.2 | 1.64 / 60.2 | element 7 |
| 13 | 11.526 | 4.4 | 1.62 / 36.3 | element 8 |
| 14 | -46.994 | 1.5 | air |  |
| 15 | 21.805 | 7.24 | 1.613 / 37 | element 9 |
| 16 | -49.501 | 4.77 | 1.805 / 25.5 | element 10 |
| 17 | 33.405 | 2 | air |  |
| 18 | -186.36 | 1.2 | 1.805 / 25.5 | element 11 |
| 19 | 23.403 | 5.06 | 1.569 / 63.1 | element 12 |
| 20 | -19.553 | 0.1 | air |  |
| 21 | 674.33 | 2.86 | 1.804 / 46.5 | element 13 |
| 22 | -42.191 | 39.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.34 | mm | 0.0694 | printed | Table I in text.md |
| bf | paraxial focus from the last surface |  | 39.6 | mm | 0.10404 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Glasses as printed in this table; they hold for all six tables.
- For close focus (object at 186.4 mm) the space between L10 and L11 (surface 17) is 1.22.
- The image frame is 24 x 36 mm.
- The space behind surface 4 is missing in the text. Used: 7.87. It was calculated from the printed
  focal length; the image distance (39.61, printed 39.6) and the focal length of groups I and II
  then agree too.
- Radius R17 is printed as "33,405". Used: 33.405.
- The glass of lens L11 is printed as 1.805 / 25.5, the same as L10.
- The table was read by an AI from the text of the patent and traced before it was taken.
