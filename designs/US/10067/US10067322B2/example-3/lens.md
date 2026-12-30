# Camera lens, 11 elements, 34.4 mm, f/1.45

- lens: US10067322B2/example-3
- source: US10067322B2
- example: Example 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 34.4
- f_number: 1.45
- half_field_deg: 32.17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system, and optical apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 34.4 mm at
f/1.45, with a half field of 32.17 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d8 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 34.4 | 1.45 | 32.17 | infinity | 5.66 | 8.15 | 39.05 |
| 2 | not given | not given | not given | 1624.55 | 5.08 | 7.99 | 39.79 |
| 3 | not given | not given | not given | 874.55 | 4.61 | 7.84 | 40.41 |
| 4 | not given | not given | not given | 374.55 | 3.37 | 7.32 | 42.17 |
| 5 | not given | not given | not given | 174.55 | 1.36 | 6.05 | 45.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -700.505 | 2.62 | 1.69895 / 30.1 | element 1 |
| 2 | 32.576 | 8.34 | air |  |
| 3 | 136.865 | 3.56 | 2.001 / 29.1 | element 2 |
| 4 | -1317.089 | 0.26 | air |  |
| 5 | 145.725 | 3.43 | 1.58313 / 59.4 | element 3 |
| 6 | 45.072 | 8.39 | air | asphere |
| 7 | 81.709 | 5.43 | 1.91082 / 35.3 | element 4 |
| 8 | -240.566 | d8 | air |  |
| 9 | 43.026 | 5.48 | 1.91082 / 35.3 | element 5 |
| 10 | 7621.861 | 4.55 | air |  |
| 11 | 95.284 | 2.96 | 1.59522 / 67.7 | element 6 |
| 12 | -244.543 | 1.53 | 1.74077 / 27.8 | element 7 |
| 13 | 33.283 | d13 | air |  |
| 14 | infinity | 7.67 | air | stop |
| 15 | -19.692 | 1.64 | 1.84666 / 23.8 | element 8 |
| 16 | -652.845 | 4.03 | 1.881 / 40.1 | element 9 |
| 17 | -47.159 | 1.34 | air |  |
| 18 | 106.269 | 7.23 | 1.59522 / 67.7 | element 10 |
| 19 | -33.447 | 0.15 | air |  |
| 20 | -135.606 | 3.98 | 1.854 / 40.4 | element 11, asphere |
| 21 | -43.58 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -3.19409E-06 | -2.62532E-09 | -3.27178E-12 | 6.19827E-15 | -7.76719E-18 |
| 20 | 0 | -6.897E-06 | -6.69346E-10 | -5.1536E-12 | 2.55311E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.4 | mm | 0.138 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distances are the printed ones, which count from the image plane, minus the length of
  the lens. With them the image stays in its plane.
- For near objects the patent prints the first two spaces only. The first lens group stands still,
  so the last space grows by what the other two lose. The printed object distances confirm it.
