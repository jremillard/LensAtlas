# Zoom lens, 16 elements, 4.69 to 88.83 mm, f/3.1 to 5.7

- lens: US9304303B2/example-2
- source: US9304303B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.69 to 88.83
- f_number: 3.1 to 5.7
- half_field_deg: 40.45 to 2.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 16 elements and 5 aspheric surfaces. The focal length is 4.69 to 88.83 mm
at f/3.1 to 5.7, with a half field of 40.45 to 2.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.69 | 3.1 | 40.45 | 0.6 | 16.607 | 4.441 | 4.801 | 2.513424 |
| 2 | 20.41 | 5 | 11.1 | 11.383 | 6.164 | 8.211 | 15.726 | 2.528163 |
| 3 | 88.83 | 5.7 | 2.58 | 22.549 | 0.1 | 10.011 | 20.35 | 2.525996 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.079 | 0.8 | 1.90366 / 31.32 | element 1 |
| 2 | 23.287 | 3.809 | 1.497 / 81.61 | element 2 |
| 3 | -124.194 | 0.1 | air |  |
| 4 | 23.579 | 2.753 | 1.7725 / 49.62 | element 3 |
| 5 | 219.882 | d5 | air |  |
| 6 | 140.3 | 0.6 | 1.91082 / 35.25 | element 4 |
| 7 | 8.552 | 2.556 | air |  |
| 8 | -9.692 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 9.118 | 0.01 | 1.514 / 42.83 | element 6 |
| 10 | 9.118 | 1.511 | 1.94595 / 17.98 | element 7 |
| 11 | -63.842 | d11 | air |  |
| 12 | infinity | 0.4 | air | stop |
| 13 | 6.783 | 1.767 | 1.76802 / 49.24 | element 8, asphere |
| 14 | 34.184 | 0.01 | 1.514 / 42.83 | element 9 |
| 15 | 34.184 | 0.5 | 1.80518 / 25.46 | element 10 |
| 16 | 7.613 | 0.01 | 1.514 / 42.83 | element 11 |
| 17 | 7.613 | 1.8 | 1.65844 / 50.85 | element 12 |
| 18 | 18.731 | 1.153 | air |  |
| 19 | -23.657 | 1.013 | 1.53048 / 55.72 | element 13, asphere |
| 20 | -16.222 | d20 | air | asphere |
| 21 | 9.854 | 2.343 | 1.58913 / 61.25 | element 14 |
| 22 | -34.329 | 0.4 | 1.8061 / 33.27 | element 15 |
| 23 | 24.531 | d23 | air |  |
| 24 | 26.601 | 1.355 | 1.53048 / 55.72 | element 16, asphere |
| 25 | 150.05 | 0.3 | air | asphere |
| 26 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.0192 | -1.564794E-04 | -8.7841026E-06 | 5.7296279E-07 | -2.3904675E-08 |
| 19 | 0 | 1.1598099E-03 | 1.4428944E-04 | -5.7810222E-06 | 1.0520578E-07 |
| 20 | 0 | 1.884528E-03 | 1.4585656E-04 | -2.6862244E-06 | 8.6458149E-08 |
| 24 | 0 | -1.9347488E-03 | 1.4096575E-04 | -7.7666941E-06 | -1.8451296E-09 |
| 25 | 0 | -2.4212416E-03 | 2.8446863E-04 | -1.8172092E-05 | 2.913665E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.69 | mm | 0.0188 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.51 | mm | 0.01 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 20.41 | mm | 0.0816 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.53 | mm | 0.0102 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 88.83 | mm | 0.355 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.53 | mm | 0.0444 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
