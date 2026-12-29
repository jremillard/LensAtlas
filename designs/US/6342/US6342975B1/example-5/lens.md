# Zoom lens, 7 elements, 38.932 to 150.357 mm, f/4.87 to 13.18

- lens: US6342975B1/example-5
- source: US6342975B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.932 to 150.357
- f_number: 4.87 to 13.18
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 7 elements and 10
aspheric surfaces. The focal length is 38.932 to 150.357 mm at f/4.87 to 13.18. The table gives 3
positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 38.932 | 4.87 | not given | 1.1008 | 14.2953 | 8.037763 |
| 2 | 76.097 | 7.831 | not given | 7.9775 | 6.6833 | 33.560547 |
| 3 | 150.357 | 13.178 | not given | 12.741 | 1.7 | 82.491222 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.871 | 2.5 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 18.2009 | 0.7697 | air | asphere |
| 3 | 93.5382 | 2.7 | 1.497 / 81.54 | element 2, asphere |
| 4 | -21.3471 | d4 | air |  |
| 5 | -161.6639 | 0.8119 | 1.8044 / 39.59 | element 3, asphere |
| 6 | 15.8782 | 0.2 | air |  |
| 7 | 8.524 | 1.7252 | 1.6393 / 44.87 | element 4, asphere |
| 8 | 17.0744 | 1.25 | air | asphere |
| 9 | infinity | 0.85 | air | stop |
| 10 | -34.6814 | 1.65 | 1.48749 / 70.23 | element 5 |
| 11 | -9.157 | d11 | air | asphere |
| 12 | -10.3401 | 4.6239 | 1.84666 / 23.78 | element 6, asphere |
| 13 | -10.7186 | 0.3227 | air | asphere |
| 14 | -10.6282 | 0.8 | 1.618 / 63.33 | element 7, asphere |
| 15 | -104.3699 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.6828E-04 | -2.7784E-06 | 3.0856E-08 | -5.4288E-11 |
| 2 | 0 | -2.8196E-04 | -4.5592E-06 | 4.5363E-08 | 3.8861E-10 |
| 3 | 0 | 8.1767E-05 | -2.3363E-06 | -3.9956E-08 | 1.3158E-09 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 7 | 0 | 2.3382E-04 | 7.9938E-06 | -2.3778E-07 | -7.5782E-09 |
| 8 | 0 | 7.0015E-04 | 1.8503E-05 | -3.6008E-07 | -1.1392E-08 |
| 11 | 0 | -8.0786E-05 | -2.7985E-06 | -5.0376E-08 | 1.3566E-09 |
| 12 | 0 | 9.9546E-05 | 1.6996E-06 | -1.9184E-08 | 1.6484E-10 |
| 13 | 0 | 5.8832E-05 | 2.973E-06 | -4.179E-08 | 2.7766E-10 |
| 14 | 0 | 4.9265E-05 | 3.3879E-06 | -5.2267E-08 | 3.5031E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.932 | mm | 0.156 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.038 | mm | 0.0322 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 76.097 | mm | 0.304 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.561 | mm | 0.134 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 150.357 | mm | 0.601 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.493 | mm | 0.33 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
