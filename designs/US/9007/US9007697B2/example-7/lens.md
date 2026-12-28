# Zoom lens, 4 elements, 6.83 to 19.32 mm, f/4.06 to 6.25

- lens: US9007697B2/example-7
- source: US9007697B2
- example: Example 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.83 to 19.32
- f_number: 4.06 to 6.25
- half_field_deg: 32.2 to 11.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 4
elements and 7 aspheric surfaces. The focal length is 6.83 to 19.32 mm at f/4.06 to 6.25, with a
half field of 32.2 to 11.73 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 6.83 | 4.06 | 32.195 | 20 | 5.65 |
| 2 | 19.32 | 6.25 | 11.73 | 1.72 | 14.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.4371 | 1.1 | 1.49023 / 57.5 | element 1, asphere |
| 2 | 6.57 | 2.29 | air | asphere |
| 3 | 6.8084 | 1.67 | 1.63355 / 23.6 | element 2, asphere |
| 4 | 9.7661 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 5.6 | 3.2 | 1.49023 / 57.5 | element 3, asphere |
| 7 | -7.8503 | 0.32 | air |  |
| 8 | -6.2454 | 1.2 | 1.63355 / 23.6 | element 4, asphere |
| 9 | -19.3121 | d9 | air | asphere |
| 10 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 11 | infinity | 7.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.7780633 | -3.428775E-03 | 4.0029165E-03 | -8.5764331E-04 | 8.2086269E-05 | -3.4960467E-08 | -6.9980109E-07 | 4.9719397E-09 |
| 2 | -1.4996645 | -5.9826274E-03 | 6.0064687E-03 | -1.5230887E-03 | 1.9098931E-04 | 1.702734E-05 | -1.0766751E-06 | -9.1139825E-07 |
| 3 | -2.3403884 | -1.6143319E-03 | 5.0451395E-04 | -3.4183912E-04 | 1.1146784E-04 | -1.1830129E-05 | -1.1912659E-06 | -3.6922285E-07 |
| 4 | -1.9413769 | -6.9413781E-05 | -1.4215029E-03 | 4.5928562E-04 | -3.7661431E-05 | -2.6559468E-05 | 6.8011956E-07 | 6.3641757E-07 |
| 6 | -6.0839983 | 4.8461663E-05 | 3.6470332E-03 | -9.9229056E-05 | -2.1064551E-04 | -3.723176E-05 | 1.4618282E-05 | 6.7879963E-07 |
| 8 | -11 | 1.6689299E-03 | -2.6497715E-03 | 1.6954148E-03 | 1.2861164E-04 | -3.8650275E-05 | -2.3045334E-05 | 8.5284758E-07 |
| 9 | -3.8192836 | 1.2263102E-03 | 3.8200541E-03 | 9.0671334E-04 | -1.7064198E-04 | -3.5444649E-06 | 6.4585099E-06 | 4.7698737E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 5.4826365E-29 | 5.4738384E-10 | -9.316006E-11 |
| 2 | -1.441992E-08 | 1.2871048E-08 | 9.775745E-10 |
| 3 | 9.9000919E-09 | 7.640842E-09 | 1.1573077E-09 |
| 4 | 7.2490547E-09 | -4.591111E-09 | -2.6347093E-10 |
| 6 | -4.8376254E-07 | 0 | 0 |
| 8 | 1.5223326E-06 | 0 | 0 |
| 9 | -1.333019E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.83 | mm | 0.0273 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 19.32 | mm | 0.0773 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
