# Zoom lens, 8 elements, 4.575 to 21.982 mm, f/3.24 to 5.48

- lens: US8488252B2/example-i
- source: US8488252B2
- example: Example I, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.575 to 21.982
- f_number: 3.24 to 5.48
- half_field_deg: 42.99 to 10.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 4.575 to 21.982 mm at f/3.24 to 5.48,
with a half field of 42.99 to 10.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5752 | 3.24164 | 42.9876 | 0.5 | 14.15 | 2.048 | 4.9461 | 0.503931 |
| 2 | 9.4589 | 3.96792 | 21.4938 | 6.3389 | 6.0612 | 5.3574 | 5.097 | 0.481342 |
| 3 | 21.9817 | 5.48053 | 10.7469 | 13.3987 | 1.45 | 13.2555 | 2.5471 | 0.485598 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.17948 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 23.56264 | 2.9 | 1.72916 / 54.7 | element 2 |
| 3 | -78.62613 | d3 | air | asphere |
| 4 | -32.30717 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.2224 | 1.5766 | air | asphere |
| 6 | 8.00312 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 16.49725 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.75256 | 2.5 | 1.85976 / 40.6 | element 5, asphere |
| 10 | -35.91834 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | 4.16751 | 0.6 | air |  |
| 12 | 27.28345 | 1.7 | 1.72916 / 54.7 | element 7 |
| 13 | -10.0604 | d13 | air |  |
| 14 | 69.06646 | 1.8 | 1.58913 / 61.3 | element 8, asphere |
| 15 | -16.68187 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.00635E-05 | 2.00336E-08 | -3.67849E-10 | 2.0957E-12 |
| 4 | 0 | 2.19524E-04 | -2.78331E-06 | 1.69876E-08 | -7.33419E-11 |
| 5 | -3.55559 | 2.64501E-03 | -6.55344E-05 | 1.99956E-06 | -3.03716E-08 |
| 9 | -0.336052 | -2.56554E-04 | -1.09572E-05 | 1.81372E-06 | 2.49143E-07 |
| 14 | 0 | 2.98603E-05 | 1.32897E-05 | -5.35963E-07 | 9.83328E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5752 | mm | 0.0183 | printed | lens table of Example I in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50403 | mm | 0.006 | printed | lens table of Example I in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.9876 deg, position 1 | 3.83 | mm | 0.0766 | printed | lens table of Example I in text.md |
| f_2 | focal length | position 2 | 9.4589 | mm | 0.0378 | printed | lens table of Example I in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48145 | mm | 0.006 | printed | lens table of Example I in text.md |
| f_3 | focal length | position 3 | 21.9817 | mm | 0.0879 | printed | lens table of Example I in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.48595 | mm | 0.011 | printed | lens table of Example I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
