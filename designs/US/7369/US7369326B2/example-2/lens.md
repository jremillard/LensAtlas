# Zoom lens, 14 elements, 7.41 to 73.97 mm, f/3.43 to 5.31

- lens: US7369326B2/example-2
- source: US7369326B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.41 to 73.97
- f_number: 3.43 to 5.31
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photot Imaging, Inc. from the patent "Imaging optical system and image
pickup apparatus". It has 14 elements and 5 aspheric surfaces. The focal length is 7.41 to 73.97 mm
at f/3.43 to 5.31. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d26 | d30 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.41 | 3.43 | not given | 0.92 | 16.36 | 4.2 | 5.22 | 1.04512 |
| 2 | 37 | 4.92 | not given | 14.68 | 3 | 5.48 | 17.29 | 1.061532 |
| 3 | 73.97 | 5.31 | not given | 19.19 | 0.5 | 18.1 | 7.17 | 1.076702 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.516 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 21.159 | 0.31 | air |  |
| 3 | 21.888 | 2.99 | 1.4875 / 70.44 | element 2 |
| 4 | 244.645 | 0.2 | air |  |
| 5 | 24.403 | 2.46 | 1.70724 / 46.84 | element 3 |
| 6 | 200.353 | d6 | air |  |
| 7 | -61.699 | 0.8 | 1.87957 / 38.32 | element 4 |
| 8 | 8.736 | 2.37 | air | asphere |
| 9 | infinity | 10.5 | air |  |
| 10 | infinity | 1.37 | air |  |
| 11 | -10.602 | 0.7 | 1.70144 / 47.13 | element 5 |
| 12 | 25.766 | 0.23 | air |  |
| 13 | 28.977 | 1.66 | 1.84666 / 23.78 | element 6 |
| 14 | -20.746 | 0.2 | air |  |
| 15 | -4476.156 | 0.6 | 1.87275 / 34.14 | element 7 |
| 16 | 11211.315 | d16 | air |  |
| 17 | infinity | 0.5 | air | stop |
| 18 | 7.986 | 4 | 1.56625 / 40.96 | element 8, asphere |
| 19 | 41.008 | 2.26 | air |  |
| 20 | 9.072 | 3.54 | 1.497 / 81.61 | element 9 |
| 21 | -6.982 | 0.7 | 1.84666 / 23.78 | element 10 |
| 22 | 381.521 | 1.31 | air |  |
| 23 | -23.246 | 3.14 | 1.883 / 40.8 | element 11 |
| 24 | 17.164 | 0.5 | air | asphere |
| 25 | 11.797 | 1.74 | 1.59701 / 36.17 | element 12 |
| 26 | -142.882 | d26 | air |  |
| 27 | 26.736 | 5 | 1.53048 / 55.72 | element 13, asphere |
| 28 | -12.687 | 0.5 | air | asphere |
| 29 | -13.062 | 1 | 1.883 / 40.8 | element 14 |
| 30 | -37.956 | d30 | air |  |
| 31 | infinity | 1.36 | 1.5168 / 64.2 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.85391E-04 | -2.43083E-06 | -7.94612E-09 |
| 18 | 0 | -3.3897E-05 | -2.63181E-08 | 0 |
| 24 | 0 | 4.76221E-04 | 1.26398E-06 | 3.8931E-08 |
| 27 | 0 | 1.37369E-05 | -2.17983E-06 | 0 |
| 28 | 0 | 2.26354E-06 | -3.5579E-06 | 4.00382E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.41 | mm | 0.0296 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 37 | mm | 0.148 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 73.97 | mm | 0.296 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text has the stop between the second and the third lens group. Surface 17 is the plane there.
