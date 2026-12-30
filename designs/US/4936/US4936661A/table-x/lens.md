# Zoom lens, 8 elements, 36.2 to 67.6 mm, f/3.5 to 5.9

- lens: US4936661A/table-x
- source: US4936661A
- example: Table X in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.6
- f_number: 3.5 to 5.9
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Opcon Associates, Inc. from the patent "Zoom lens with short back focal length". It
has 8 elements with spherical surfaces only. The focal length is 36.2 to 67.6 mm at f/3.5 to 5.9.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d11 | d15 |
|---|---|---|---|---|---|
| 1 | 36.2 | 3.5 | 4.789 | 11.563 | 9.592 |
| 2 | 49.8 | not given | 2.21 | 10.159 | 18.969 |
| 3 | 67.6 | 5.9 | 0.5 | 8.861 | 31.596 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.9185 | 1.3 | 1.7762 / 49.41 | element 1 |
| 2 | 36.7139 | 0.1 | air |  |
| 3 | 23.042 | 2.3 | 1.81264 / 25.27 | element 2 |
| 4 | 44.9431 | d4 | air |  |
| 5 | 34.0079 | 3.25 | 1.72792 / 37.74 | element 3 |
| 6 | -32.3636 | 0.2 | air |  |
| 7 | 17.6823 | 4.4 | 1.51201 / 63.23 | element 4 |
| 8 | -13.5445 | 1 | 1.81264 / 25.27 | element 5 |
| 9 | 413.7703 | 2.3721 | air |  |
| 10 | -40.7759 | 7.0473 | 1.66884 / 35.62 | element 6 |
| 11 | -19.3292 | d11 | air |  |
| 12 | -10.4914 | 1.2 | 1.79014 / 43.71 | element 7 |
| 13 | -903.7652 | 0.2 | air |  |
| 14 | 188.3742 | 4.6894 | 1.81264 / 25.27 | element 8 |
| 15 | -37.1374 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Table X in text.md |
| f_2 | focal length | position 2 | 49.8 | mm | 0.199 | printed | Table X in text.md |
| f_3 | focal length | position 3 | 67.6 | mm | 0.27 | printed | Table X in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent says that this lens is scaled for a picture diagonal of 43.2 mm; half of that is
  used.
- The patent gives refractive indices and Abbe numbers for the e line (546.1 nm).
- The lenses are scaled for a picture diagonal of 43.2 mm.
- The printed image distance is the place of best focus. It is up to 0.2 mm away from the paraxial
  focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
