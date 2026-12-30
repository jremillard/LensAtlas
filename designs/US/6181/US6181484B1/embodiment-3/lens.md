# Zoom lens, 7 elements, 22.6 to 58 mm, f/6.2 to 7.1

- lens: US6181484B1/embodiment-3
- source: US6181484B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 22.6 to 58
- f_number: 6.2 to 7.1
- half_field_deg: 37.35 to 16.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Compact two-group wide-angle zoom
lens". It has 7 elements and 7 aspheric surfaces. The focal length is 22.6 to 58 mm at f/6.2 to 7.1,
with a half field of 37.35 to 16.55 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 1.215 behind surface 4, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 22.6 | 6.2 | 37.35 | 6.33 | 5.073306 |
| 2 | 58 | 7.1 | 16.55 | 0.35 | 36.177641 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.919 | 1.57 | 1.84665 / 23.9 | element 1 |
| 2 | -17.788 | 0.1 | air |  |
| 3 | 16.735 | 2.34 | 1.58913 / 61.2 | element 2, asphere |
| 4 | 38.632 | 2.43 | air | asphere |
| 5 | 141.545 | 1.5 | 1.58913 / 61.2 | element 3, asphere |
| 6 | -39.443 | 0.65 | air | asphere |
| 7 | 28.486 | 2.58 | 1.48749 / 70.4 | element 4 |
| 8 | -18.651 | d8 | air | asphere |
| 9 | -18.932 | 1.6 | 1.49023 / 57.5 | element 5, asphere |
| 10 | -19.003 | 0.1 | air | asphere |
| 11 | -88.547 | 1.2 | 1.84665 / 23.9 | element 6 |
| 12 | -51.749 | 3.31 | air |  |
| 13 | -7.316 | 0.95 | 1.80236 / 46.7 | element 7 |
| 14 | -27.186 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.91578 | -1.91757E-05 | 1.28614E-07 | -1.10816E-08 | 8.72131E-11 |
| 4 | -0.0289 | 0 | -2.18283E-07 | -9.98124E-09 | -2.90363E-10 |
| 5 | -0.0671 | 3.27183E-04 | 4.54893E-06 | -7.21002E-08 | -1.24349E-09 |
| 6 | -0.31232 | 3.84013E-04 | 8.23351E-06 | -7.32471E-08 | 8.61178E-10 |
| 8 | 1.79275 | -3.75961E-05 | -2.16012E-06 | -3.7021E-08 | -1.92628E-10 |
| 9 | 2.05453 | 4.95951E-04 | 2.29732E-07 | 5.7217E-09 | -6.59658E-10 |
| 10 | 6.33984 | 3.7142E-04 | 1.80256E-06 | -5.37309E-08 | 5.85641E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.6 | mm | 0.0904 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 58 | mm | 0.232 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the shutter, which is the stop, between the parts G1A and G1B of the first
  lens group, in the space behind surface 4. Its place there is not printed, so the middle is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
