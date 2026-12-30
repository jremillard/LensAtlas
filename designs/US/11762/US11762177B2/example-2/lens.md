# Zoom lens, 19 elements, 4.36 to 172.12 mm, f/1.65 to 4.94

- lens: US11762177B2/example-2
- source: US11762177B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.36 to 172.12
- f_number: 1.65 to 4.94
- half_field_deg: 36.28 to 1.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 19 elements and 2 aspheric surfaces. The focal length is 4.36 to 172.12 mm at
f/1.65 to 4.94, with a half field of 36.28 to 1.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d17 | d28 | d31 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.36 | 1.65 | 36.28 | 0.56 | 41.6 | 14.18 | 2.5 | 2.1 | 5.383605 |
| 2 | 42.74 | 3 | 4.28 | 33.2 | 8.96 | 6.64 | 8.16 | 3.98 | 5.367115 |
| 3 | 172.12 | 4.94 | 1.07 | 40.36 | 1.8 | 1.4 | 3.81 | 13.57 | 5.361879 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 278.746 | 1.55 | 1.804 / 46.5 | element 1 |
| 2 | 40.451 | 6.97 | 1.497 / 81.5 | element 2 |
| 3 | -235.578 | 0.15 | air |  |
| 4 | 66.244 | 1.31 | 1.6968 / 55.5 | element 3 |
| 5 | 41.33 | 5.24 | 1.497 / 81.5 | element 4 |
| 6 | -765.109 | 0.1 | air |  |
| 7 | 34.458 | 5.78 | 1.497 / 81.5 | element 5 |
| 8 | 2176.812 | d8 | air |  |
| 9 | 650.036 | 0.8 | 1.804 / 46.5 | element 6 |
| 10 | 8.417 | 3.24 | air |  |
| 11 | -80.003 | 0.6 | 1.7725 / 49.6 | element 7 |
| 12 | 20.386 | 2.2 | air |  |
| 13 | -17.034 | 0.6 | 1.6968 / 55.5 | element 8 |
| 14 | 133.598 | 0.09 | air |  |
| 15 | 28.891 | 2.64 | 1.85478 / 24.8 | element 9 |
| 16 | -26.717 | d16 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 12.854 | 4.9 | 1.497 / 81.5 | element 10 |
| 19 | 30.948 | 1.12 | air |  |
| 20 | 11.3 | 6.36 | 1.497 / 81.5 | element 11, asphere |
| 21 | -27.899 | 0.99 | air | asphere |
| 22 | -25.209 | 0.7 | 1.804 / 46.5 | element 12 |
| 23 | 13.309 | 0.69 | air |  |
| 24 | 23.46 | 0.6 | 1.7725 / 49.6 | element 13 |
| 25 | 7.612 | 4.55 | 1.497 / 81.5 | element 14 |
| 26 | -34.298 | 0.15 | air |  |
| 27 | 11.551 | 4.04 | 1.497 / 81.5 | element 15 |
| 28 | -29.708 | d28 | air |  |
| 29 | -1055.074 | 2.5 | 1.95906 / 17.5 | element 16 |
| 30 | -15.343 | 0.4 | 1.90525 / 35 | element 17 |
| 31 | 8.769 | d31 | air |  |
| 32 | 10.982 | 0.5 | 1.84666 / 23.8 | element 18 |
| 33 | 6.982 | 4.32 | 1.63854 / 55.4 | element 19 |
| 34 | -20.298 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -0.838297 | 4.15595E-05 | 3.357E-07 | 8.80528E-10 | 1.96715E-11 |
| 21 | -3.69828 | 1.28809E-04 | -5.21399E-07 | -1.63897E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.36 | mm | 0.0174 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 42.74 | mm | 0.171 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 172.12 | mm | 0.688 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.4 | mm | 0.0861 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
