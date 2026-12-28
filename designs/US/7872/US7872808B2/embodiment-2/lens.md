# Zoom lens, 9 elements, 5.13 to 32.32 mm, f/2.77 to 5.66

- lens: US7872808B2/embodiment-2
- source: US7872808B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 32.32
- f_number: 2.77 to 5.66
- half_field_deg: 37.03 to 6.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 9 elements and 9 aspheric surfaces. The focal length is 5.13 to 32.32 mm at f/2.77 to
5.66, with a half field of 37.03 to 6.83 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 2.77 | 37.03 | 0.66 | 21.56 | 6.93 | 2.47 | 1.357216 |
| 2 | 14.66 | 3.93 | 14.78 | 9.54 | 6.38 | 11.92 | 5.39 | 1.381198 |
| 3 | 32.32 | 5.66 | 6.83 | 18.17 | 1.74 | 23.85 | 6.71 | 1.412694 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 205.886 | 2.42 | 1.8352 / 53 | element 1 |
| 2 | -60.783 | d2 | air | asphere |
| 3 | -125.455 | 0.05 | 1.63555 / 22.7 | element 2, asphere |
| 4 | 2463.893 | 0.8 | 1.9873 / 36.6 | element 3 |
| 5 | 7.449 | 0.05 | 1.52415 / 51.5 | element 4 |
| 6 | 6.241 | 1.98 | air | asphere |
| 7 | 10.936 | 1.93 | 2.14352 / 17.8 | element 5, asphere |
| 8 | 18.946 | d8 | air | asphere |
| 9 | infinity | -0.6 | air | stop |
| 10 | 5.541 | 1.74 | 1.58913 / 61.1 | element 6, asphere |
| 11 | -30.842 | 0.1 | air | asphere |
| 12 | 5.257 | 1.03 | 1.497 / 81.5 | element 7 |
| 13 | 8.588 | 0.5 | 1.80518 / 25.4 | element 8 |
| 14 | 3.611 | d14 | air |  |
| 15 | 13.105 | 1.6 | 1.864 / 40.6 | element 9, asphere |
| 16 | 49.433 | d16 | air | asphere |
| 17 | infinity | 1 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -4.20005 | 1.4249E-06 | -2.00813E-08 | 4.45186E-10 | -3.30563E-12 |
| 3 | 0 | 1.89494E-04 | -3.47818E-06 | 9.55476E-09 | -1.0302E-11 |
| 6 | -0.0901718 | -6.19642E-04 | 2.5466E-05 | -1.20602E-07 | -1.77057E-08 |
| 7 | 0 | -5.0356E-04 | 1.11097E-05 | 6.13466E-08 | -3.96253E-09 |
| 8 | 0 | -4.52562E-04 | 7.86727E-06 | -3.30406E-08 | -1.92857E-09 |
| 10 | 0.195352 | -5.92223E-04 | -2.55189E-05 | -6.20806E-07 | 0 |
| 11 | -47.0195 | 1.13523E-04 | -1.83237E-05 | 5.13481E-07 | 0 |
| 15 | -2.41767 | 5.46963E-05 | -3.80283E-06 | 2.22888E-07 | -9.22607E-09 |
| 16 | 0 | -1.00773E-04 | -1.77791E-06 | 7.88637E-08 | -6.45996E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.66 | mm | 0.0586 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 32.32 | mm | 0.129 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
