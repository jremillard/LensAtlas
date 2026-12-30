# Zoom lens, 11 elements, 6.84 to 19.52 mm, f/4.01 to 5.59

- lens: US8405914B2/example-1
- source: US8405914B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.84 to 19.52
- f_number: 4.01 to 5.59
- half_field_deg: 29.7 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 11 elements and 8 aspheric surfaces. The focal length is 6.84 to 19.52 mm at f/4.01 to 5.59,
with a half field of 29.7 to 11.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.84 | 4.01 | 29.7 | 0.45 | 5.017 | 4.485 | 3.269 | 2.619 | 1.811877 |
| 2 | 11.5 | 4.66 | 18.8 | 2.426 | 3.041 | 2.599 | 3.435 | 4.339 | 1.788452 |
| 3 | 19.52 | 5.59 | 11.3 | 4.085 | 1.382 | 0.5 | 3 | 6.873 | 1.808399 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.94595 / 18 | element 1 |
| 2 | 17.447 | 1.08 | air |  |
| 3 | infinity | 7.25 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 11.178 | 2.49 | 1.80139 / 45.4 | element 2, asphere |
| 6 | -18.709 | d6 | air | asphere |
| 7 | -19.212 | 0.5 | 1.90366 / 31.3 | element 3 |
| 8 | 9.863 | 0.9 | air |  |
| 9 | -26.012 | 0.5 | 1.72916 / 54.7 | element 4 |
| 10 | 5.918 | 1.08 | 1.94595 / 18 | element 5 |
| 11 | 14.138 | d11 | air |  |
| 12 | infinity | 0.94 | air | stop |
| 13 | 14.86 | 0.9 | 1.80518 / 25.4 | element 6 |
| 14 | 73.122 | d14 | air |  |
| 15 | 6.319 | 1.43 | 1.58332 / 59.3 | element 7, asphere |
| 16 | 64.519 | 0.89 | air | asphere |
| 17 | 14.673 | 0.55 | 1.90366 / 31.3 | element 8 |
| 18 | 4.378 | 2.48 | 1.497 / 81.6 | element 9 |
| 19 | -8.677 | d19 | air |  |
| 20 | 14.207 | 0.95 | 1.607 / 27 | element 10, asphere |
| 21 | 5.404 | d21 | air | asphere |
| 22 | 9.74 | 1.6 | 1.53048 / 55.7 | element 11, asphere |
| 23 | 11.682 | 1.5 | air | asphere |
| 24 | infinity | 1.2 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -1.70736E-04 | -1.47541E-06 | 1.55312E-07 | -7.62058E-09 | -1.45318E-08 |
| 6 | 0 | -2.11701E-06 | 2.69375E-06 | -4.41401E-08 | -3.63105E-09 | -1.45318E-08 |
| 15 | 0 | -2.14515E-04 | 3.53922E-05 | -5.45867E-06 | 3.65419E-07 | -1.45318E-08 |
| 16 | 0 | 5.43332E-04 | 3.64851E-05 | -6.48052E-06 | 4.59435E-07 | -1.45318E-08 |
| 20 | 0 | 8.20665E-04 | -2.33247E-05 | 6.62358E-06 | 2.58481E-07 | -1.45318E-08 |
| 21 | 0 | 1.06019E-03 | -1.58835E-05 | -5.54102E-07 | 1.23587E-06 | -1.45318E-08 |
| 22 | 0 | -1.96443E-03 | 1.98594E-04 | -2.04302E-05 | 9.87164E-07 | -1.45318E-08 |
| 23 | 0 | -4.11467E-03 | 3.07054E-04 | -2.69047E-05 | 1.2121E-06 | -1.73429E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.84 | mm | 0.0274 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 29.7 deg, position 1 | 3.32 | mm | 0.0664 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 19.52 | mm | 0.0781 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
