# Zoom lens, 7 elements, 38.8 to 100.9 mm, f/3.8 to 8.4

- lens: US4936661A/table-ix
- source: US4936661A
- example: Table IX in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.8 to 100.9
- f_number: 3.8 to 8.4
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Opcon Associates, Inc. from the patent "Zoom lens with short back focal length". It
has 7 elements with spherical surfaces only. The focal length is 38.8 to 100.9 mm at f/3.8 to 8.4.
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

| position | focal length | F-number | d4 | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 38.8 | 3.8 | 13.551 | 24.124 | 10.71 |
| 2 | 49.9 | not given | 9.34 | 22.44 | 19.444 |
| 3 | 100.9 | 8.4 | 0.5 | 20.94 | 51.878 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.3183 | 1.3 | 1.77618 / 49.49 | element 1 |
| 2 | 28.1969 | 1.0015 | air |  |
| 3 | 27.202 | 3.2 | 1.81264 / 25.27 | element 2 |
| 4 | 80.9608 | d4 | air |  |
| 5 | 41.5626 | 3.3 | 1.51976 / 51.97 | element 3 |
| 6 | -38.2214 | 0.2 | air |  |
| 7 | 17.4343 | 4.1 | 1.48912 / 70.57 | element 4 |
| 8 | -31.0274 | 3.4604 | 1.81264 / 25.27 | element 5 |
| 9 | 296.1301 | d9 | air |  |
| 10 | -10.6703 | 1.2 | 1.7762 / 49.41 | element 6 |
| 11 | -25.183 | 0.2 | air |  |
| 12 | -243.6491 | 4.4 | 1.81264 / 25.27 | element 7 |
| 13 | -41.1776 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8 | mm | 0.155 | printed | Table IX in text.md |
| f_2 | focal length | position 2 | 49.9 | mm | 0.2 | printed | Table IX in text.md |
| f_3 | focal length | position 3 | 100.9 | mm | 0.404 | printed | Table IX in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent says that this lens is scaled for a picture diagonal of 43.2 mm; half of that is
  used.
- The patent gives refractive indices and Abbe numbers for the e line (546.1 nm).
- The lenses are scaled for a picture diagonal of 43.2 mm.
- The printed image distance is the place of best focus. It is up to 0.22 mm away from the paraxial
  focus.
- The text prints the last space of the third position as "51/878"; it is 51.878. The surface table
  prints 51.7674 there.
- The table was read by an AI from the text of the patent and traced before it was taken.
