# Zoom lens, 9 elements, 6.62 to 45.31 mm, f/3.35 to 5.08

- lens: US7605987B2/example-3
- source: US7605987B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 45.31
- f_number: 3.35 to 5.08
- half_field_deg: 33.265 to 4.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and imaging apparatus
incorporating the same". It has 9 elements and 5 aspheric surfaces. The focal length is 6.62 to
45.31 mm at f/3.35 to 5.08. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.35 | 33.265 | 0.51 | 14.63 | 4.4 | 4.78 |
| 2 | 17.07 | 4.33 | 12.91 | 6.44 | 7.65 | 9.94 | 5.28 |
| 3 | 45.31 | 5.08 | 4.93 | 11.68 | 0.89 | 14.45 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 25.384 | 0.15 | air |  |
| 3 | 17.78 | 3.27 | 1.7433 / 49.33 | element 2 |
| 4 | -43.588 | d4 | air | asphere |
| 5 | -16.052 | 0.9 | 1.52542 / 55.78 | element 3, asphere |
| 6 | 23.822 | 1.59 | air |  |
| 7 | -12.053 | 0.65 | 1.883 / 40.76 | element 4 |
| 8 | 11.258 | 0.26 | air |  |
| 9 | 14.897 | 1.8 | 1.94595 / 17.98 | element 5 |
| 10 | -129.545 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 4.388 | 2.26 | 1.58313 / 59.46 | element 6, asphere |
| 13 | -20.81 | 0.15 | air | asphere |
| 14 | 6.227 | 1 | 1.48749 / 70.44 | element 7 |
| 15 | 6.99 | 0.45 | 2.00069 / 25.46 | element 8 |
| 16 | 3.277 | d16 | air |  |
| 17 | 21.235 | 2.9 | 1.52542 / 55.78 | element 9, asphere |
| 18 | -15.314 | d18 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 3.39461E-05 | -3.65869E-08 | -1.82128E-10 | 1.98803E-12 | -2.18032E-10 |
| 5 | 0 | 5.46881E-04 | -5.7679E-06 | 9.86193E-08 | -4.64292E-10 | -2.18032E-10 |
| 12 | 0 | -1.08257E-03 | 2.98331E-06 | -5.81809E-06 | 5.17844E-07 | -2.18032E-10 |
| 13 | 0 | 6.9358E-04 | 4.92321E-05 | -9.09965E-06 | 1.09484E-06 | -2.18032E-10 |
| 17 | 0 | 1.46053E-04 | 9.29281E-06 | -4.6644E-07 | 1.39988E-08 | -2.18032E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 17.07 | mm | 0.0683 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 45.31 | mm | 0.181 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
