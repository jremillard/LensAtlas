# Zoom lens, 5 elements, 28.64 to 67.96 mm, f/4.65 to 11.03

- lens: US6333824B1/embodiment-2
- source: US6333824B1
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.64 to 67.96
- f_number: 4.65 to 11.03
- half_field_deg: 30.53 to 14.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system consisting of two lens
units". It has 5 elements and 3 aspheric surfaces. The focal length is 28.64 to 67.96 mm at f/4.65
to 11.03, with a half field of 30.53 to 14.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 28.64 | 4.65 | 30.53 | 9.85044 | 6.6753 |
| 2 | 44.01 | 7.15 | 21.3 | 4.9896 | 21.1859 |
| 3 | 67.96 | 11.03 | 14.25 | 1.8 | 43.77995 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -101.5396 | 1 | 1.7847 / 26.29 | element 1 |
| 2 | 68.3296 | 0.3 | air |  |
| 3 | 12.8008 | 1.5 | 1.58423 / 30.49 | element 2, asphere |
| 4 | 12.1942 | 2.8953 | air | asphere |
| 5 | 72.27 | 2.8 | 1.51633 / 64.14 | element 3 |
| 6 | -8.9543 | 0.8 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -33.148 | 2.2093 | 1.57501 / 41.5 | element 4, asphere |
| 9 | -24.5133 | 4.7605 | air |  |
| 10 | -8.1596 | 1.2 | 1.72916 / 54.68 | element 5 |
| 11 | -25.1338 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.0015 | -4.3261E-04 | -2.1976E-05 | 9.1166E-08 | 1.3275E-10 |
| 4 | 0.0005 | -1.1509E-04 | -2.3823E-05 | 3.9941E-07 | -2.8692E-10 |
| 8 | -0.0543 | 1.2482E-04 | 1.2087E-06 | 6.8679E-09 | -5.8816E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.64 | mm | 0.115 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.6753 | mm | 0.17184 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 44.01 | mm | 0.176 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.1859 | mm | 0.26406 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 67.96 | mm | 0.272 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.77995 | mm | 0.40776 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_4 of surface 8 is printed as -1.2482 x 10^-4 and was read as positive, as in the other
  embodiments: only then do the rays of the full aperture and of the field meet.
- The table was read by an AI from the text of the patent and traced before it was taken.
