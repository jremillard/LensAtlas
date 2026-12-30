# Telephoto lens, 17 elements, 585 mm, f/4.12, diffractive

- lens: US8064145B2/example-1
- source: US8064145B2
- example: Numerical Example 1, in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 585
- f_number: 4.12
- half_field_deg: 2.12
- wavelength_um: 0.5876
- reading: AI

## Description

A long telephoto lens by Canon from the patent "Optical system and optical apparatus using the
same". It has 17 elements. A diffractive face and one very dispersive thin element correct the color
errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.302 | 23.57 | 1.48749 / 70.2 | element 1 |
| 2 | 1072.651 | 5 | 1.63555 / 22.7 | element 2 |
| 3 | -1534.215 | 32.22 | air |  |
| 4 | 110.965 | 13.43 | 1.49700 / 81.5 | element 3 |
| 5 | 550.128 | 5.33 | air |  |
| 6 | -557.521 | 4 | 2.00330 / 28.3 | element 4 |
| 7 | 246.906 | 3.21 | air |  |
| 8 | 119.244 | 19.28 | 1.43384 / 95.2 | element 5 |
| 9 | -914.752 | 0.15 | air |  |
| 10 | 63.666 | 5.3 | 1.43875 / 94.9 | element 6 |
| 11 | 47.866 | 48.02 | air |  |
| 12 | -39183.386 | 3.5 | 2.00330 / 28.3 | element 7 |
| 13 | -169.313 | 1.8 | 1.83481 / 42.7 | element 8 |
| 14 | 82.052 | 0 | air |  |
| 15 | infinity | 26.36 | air |  |
| 16 | infinity | 0.17 | air | stop |
| 17 | 209.488 | 1.3 | 2.00330 / 28.3 | element 9 |
| 18 | 52.107 | 5.86 | 1.71300 / 53.9 | element 10 |
| 19 | 89.636 | 1.5 | air |  |
| 20 | 57.034 | 5 | 1.63854 / 55.4 | element 11 |
| 21 | 225.833 | 6.8 | 1.60562 / 43.7 | element 12 |
| 22 | 1464.161 | 10.08 | air |  |
| 23 | -68.262 | 1.3 | 1.88300 / 40.8 | element 13 |
| 24 | 2237.697 | 2 | air |  |
| 25 | -192.953 | 7 | 1.84666 / 23.8 | element 14 |
| 26 | -58.561 | 3 | 1.88300 / 40.8 | element 15 |
| 27 | -63.21 | 80.71 | air |  |
| 28 | 83.358 | 10 | 1.57135 / 53.0 | element 16 |
| 29 | -39.96 | 3.71 | 1.60300 / 65.4 | diffractive, element 17, diffractive |
| 30 | 150.915 | 3 | air |  |
| 31 | infinity | 2 | 1.51633 / 64.2 | cover glass |
| 32 | infinity | 67.92 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 29 | 8.43497E-05 | 6.35035E-09 | -4.14939E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 585 | mm | 2.34 | printed | lens table of Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The phase terms C1, C2, C3 of the patent are C2, C4, C6 here. They count as an added optical path
  in mm: with that sign the printed focal lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
