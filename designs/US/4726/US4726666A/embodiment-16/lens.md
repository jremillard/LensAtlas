# Zoom lens for a 35 mm camera, 10 elements, 28.92 to 68 mm, f/4 to 4.5

- lens: US4726666A/embodiment-16
- source: US4726666A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.92 to 68
- f_number: 4 to 4.5
- half_field_deg: 38 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A standard zoom lens for a 35 mm camera with two groups, a negative one in front and a positive one
behind. The last lens is thin and has two aspheric faces. 10 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 28.92 | 4 | 38 | 39 | 37.15 |
| 2 | 44.34 | not given | not given | 16 | 48.52 |
| 3 | 68 | 4.5 | 17.5 | 1 | 65.95 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.457 | 4.3 | 1.62299 / 58.2 | element 1 |
| 2 | 270.213 | 0.2 | air |  |
| 3 | 109.605 | 1.8 | 1.83400 / 37.2 | element 2 |
| 4 | 23.5 | 6.9 | air |  |
| 5 | 460 | 1.4 | 1.71300 / 53.8 | element 3 |
| 6 | 37.284 | 4.5 | air |  |
| 7 | 35.574 | 4.1 | 1.80518 / 25.4 | element 4 |
| 8 | 110.398 | d8 | air |  |
| 9 | 31.069 | 3.5 | 1.65844 / 50.9 | element 5 |
| 10 | 513.594 | 2.3 | air |  |
| 11 | 27.901 | 3.5 | 1.61272 / 58.7 | element 6 |
| 12 | 46.978 | 0.2 | air |  |
| 13 | 21.213 | 3.5 | 1.61272 / 58.7 | element 7 |
| 14 | 44.618 | 1.2 | air |  |
| 15 | 205.468 | 4.8 | 1.84666 / 23.8 | element 8 |
| 16 | 15.477 | 3 | air |  |
| 17 | -810.657 | 1.5 | 1.83400 / 37.2 | element 9, asphere |
| 18 | 75.063 | 0.2 | air | asphere |
| 19 | 31.561 | 3.5 | 1.60342 / 38.0 | element 10 |
| 20 | -38.24 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 17 | 1.75422 | -4.52256E-06 | -2.95369E-07 | -3.12816E-09 | 8.71477E-10 | 3.07059E-10 | 8.91919E-11 | 1.5964E-11 | 8.34477E-13 | -5.83606E-13 |
| 18 | -1.20752 | 5.19195E-06 | 2.21185E-07 | -2.2531E-08 | -9.73761E-10 | 6.19352E-10 | 1.42268E-10 | 1.44367E-11 | -3.00474E-13 | -4.29547E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.92 | mm | 0.1157 | printed | table of embodiment 16 in text.md |
| f_2 | focal length | position 2 | 44.34 | mm | 0.1774 | printed | table of embodiment 16 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | table of embodiment 16 in text.md |
| bf_1 | back focal distance | position 1 | 37.15 | mm | 0.111 | printed | table of embodiment 16 in text.md |
| bf_2 | back focal distance | position 2 | 48.52 | mm | 0.146 | printed | table of embodiment 16 in text.md |
| bf_3 | back focal distance | position 3 | 65.95 | mm | 0.198 | printed | table of embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the exponents 4 to 12, odd ones among them, as printed.
- The printed focal lengths of the two groups, -50.93 and 37.54 mm, follow from the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the Abbe number of surface 19 is 38.0, not 28.0. The patent prints 28.0.
  Of 478 patents in LensAtlas with this index, 476 print an Abbe number within 0.25 of 38.0. The
  focus for blue and red light (486 and 656 nm) then differs by 0.76 % of the focal length instead
  of 2.3 %.
