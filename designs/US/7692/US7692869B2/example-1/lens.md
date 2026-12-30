# Zoom lens, 13 elements, 7.08 to 70.69 mm, f/2.88 to 5.42

- lens: US7692869B2/example-1
- source: US7692869B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.08 to 70.69
- f_number: 2.88 to 5.42
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking lens unit". It has
13 elements and 5 aspheric surfaces. The focal length is 7.08 to 70.69 mm at f/2.88 to 5.42. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d25 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 7.08 | 2.88 | not given | 0.615 | 16.991 | 1.335 | 4.96 |
| 2 | 35.38 | 4.68 | not given | 13.418 | 1.382 | 2.118 | 19.788 |
| 3 | 70.69 | 5.42 | not given | 19.757 | 0.5 | 20.788 | 2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.778 | 0.8 | 1.84719 / 23.97 | element 1 |
| 2 | 21.726 | 0.2 | air |  |
| 3 | 21.688 | 2.818 | 1.4875 / 70.44 | element 2 |
| 4 | 203.496 | 0.2 | air |  |
| 5 | 26.151 | 2.257 | 1.67357 / 48.64 | element 3 |
| 6 | 153.926 | d6 | air |  |
| 7 | 1473.057 | 0.8 | 1.87514 / 35.49 | element 4 |
| 8 | 8.012 | 2.526 | air | asphere |
| 9 | infinity | 4.9 | 1.84666 / 23.82 |  |
| 10 | infinity | 4.9 | 1.84666 / 23.82 |  |
| 11 | infinity | 1.491 | air |  |
| 12 | -9.445 | 0.7 | 1.67291 / 48.68 | element 5 |
| 13 | 24.074 | 0.231 | air |  |
| 14 | 26.688 | 1.755 | 1.84666 / 23.78 | element 6 |
| 15 | -19.389 | d15 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 7.811 | 2.308 | 1.55338 / 43.56 | element 7, asphere |
| 18 | 52.129 | 2.866 | air |  |
| 19 | 7.995 | 3.633 | 1.497 / 81.61 | element 8 |
| 20 | -7.376 | 1.963 | 1.84666 / 23.78 | element 9 |
| 21 | 164.483 | 1.333 | air |  |
| 22 | -21.475 | 1 | 1.883 / 40.8 | element 10 |
| 23 | 17.966 | 0.5 | air | asphere |
| 24 | 13.097 | 2.445 | 1.71252 / 26.81 | element 11 |
| 25 | 226.395 | d25 | air |  |
| 26 | 88.719 | 2.318 | 1.53048 / 55.72 | element 12, asphere |
| 27 | -24.39 | 0.5 | air | asphere |
| 28 | -17.028 | 1.649 | 1.84666 / 23.82 | element 13 |
| 29 | -19.743 | d29 | air |  |
| 30 | infinity | 1.357 | 1.5168 / 64.2 |  |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.41595E-04 | -6.37065E-07 | -5.48333E-08 |
| 17 | 0 | -3.5159E-05 | 1.29793E-07 | 0 |
| 23 | 0 | 6.81281E-04 | 3.75723E-06 | 3.8931E-08 |
| 26 | 0 | -2.24288E-04 | -8.50404E-06 | 0 |
| 27 | 0 | -2.42179E-04 | -9.11275E-06 | 4.69272E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.08 | mm | 0.0283 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 35.38 | mm | 0.142 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 70.69 | mm | 0.283 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.03 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.03 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.055 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
