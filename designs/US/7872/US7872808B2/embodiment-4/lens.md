# Zoom lens, 8 elements, 5.13 to 36.94 mm, f/2.74 to 5.88

- lens: US7872808B2/embodiment-4
- source: US7872808B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 36.94
- f_number: 2.74 to 5.88
- half_field_deg: 37.03 to 5.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 8 elements and 9 aspheric surfaces. The focal length is 5.13 to 36.94 mm at f/2.74 to
5.88, with a half field of 37.03 to 5.98 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 2.74 | 37.03 | 0.66 | 22.63 | 7.15 | 1.86 | 1.695302 |
| 2 | 16.23 | 4.03 | 13.41 | 10.55 | 6.06 | 12.37 | 5 | 1.703463 |
| 3 | 36.94 | 5.88 | 5.98 | 19.66 | 1.54 | 24.17 | 5.56 | 1.71058 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.036 | 2.42 | 1.755 / 71.5 | element 1 |
| 2 | -67.757 | 0.05 | 1.52415 / 51.5 | element 2 |
| 3 | -81.87 | d3 | air | asphere |
| 4 | -691.037 | 0.8 | 1.9873 / 36.6 | element 3, asphere |
| 5 | 6.621 | 1.79 | air | asphere |
| 6 | 11.236 | 1.93 | 2.2326 / 16.9 | element 4, asphere |
| 7 | 19.132 | d7 | air | asphere |
| 8 | infinity | -0.6 | air | stop |
| 9 | 5.816 | 1.74 | 1.56907 / 71.3 | element 5, asphere |
| 10 | -30.88 | 0.1 | air | asphere |
| 11 | 5.168 | 1.03 | 1.497 / 81.5 | element 6 |
| 12 | 6.392 | 0.5 | 1.80809 / 22.8 | element 7 |
| 13 | 3.651 | d13 | air |  |
| 14 | 15.329 | 1.6 | 1.864 / 40.6 | element 8, asphere |
| 15 | 61.377 | d15 | air | asphere |
| 16 | infinity | 1 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.665055 | 2.04714E-06 | 2.08825E-08 | -7.93176E-11 | -1.23823E-12 |
| 4 | 0 | 3.76401E-05 | -5.36942E-07 | -3.11164E-09 | -4.2736E-11 |
| 5 | -0.149852 | -3.17284E-04 | 1.1548E-05 | -5.3583E-09 | -7.66093E-09 |
| 6 | 0 | -4.39203E-04 | 1.00183E-05 | 1.67216E-08 | -2.19497E-09 |
| 7 | 0 | -4.17279E-04 | 6.4747E-06 | 2.13212E-08 | -2.20793E-09 |
| 9 | 0.153619 | -5.27241E-04 | -1.26186E-05 | -6.35361E-07 | 0 |
| 10 | -35.0862 | 7.37124E-05 | -5.06898E-06 | -9.65442E-08 | 0 |
| 14 | -6.21752 | -5.72975E-04 | -7.36094E-06 | 5.41108E-07 | -2.44148E-08 |
| 15 | 0 | -9.41787E-04 | 2.03926E-06 | 1.7726E-07 | -1.32476E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 16.23 | mm | 0.0649 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 36.94 | mm | 0.148 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
