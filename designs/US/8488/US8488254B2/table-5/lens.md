# Zoom lens, 11 elements, 5.47 to 15.6 mm, f/1.2 to 2.3

- lens: US8488254B2/table-5
- source: US8488254B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.47 to 15.6
- f_number: 1.2 to 2.3
- half_field_deg: 40.9 to 16.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens optical system and image
pickup apparatus having the same". It has 11 elements and 9 aspheric surfaces. The focal length is
5.47 to 15.6 mm at f/1.2 to 2.3, with a half field of 40.9 to 16.43 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.47 | 1.2 | 40.9 | 0.821 | 13.169 | 4.356 | 2.008 | 0.61326 |
| 2 | 9.31 | 1.8 | 27.86 | 4.981 | 4.501 | 6.663 | 2.956 | 0.62362 |
| 3 | 15.6 | 2.3 | 16.43 | 13.692 | 0.774 | 10.274 | 2.515 | 0.65142 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.778 | 0.7 | 2.00272 / 19.32 | element 1 |
| 2 | 27.627 | 3.804 | 1.91082 / 35.25 | element 2 |
| 3 | infinity | d3 | air |  |
| 4 | 279.832 | 0.7 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 8 | 4.419 | air | asphere |
| 6 | -17.865 | 0.5 | 1.48749 / 70.44 | element 4 |
| 7 | 33.893 | 0.5 | air |  |
| 8 | 16.77 | 1.881 | 2.00178 / 19.32 | element 5, asphere |
| 9 | 52.572 | d9 | air | asphere |
| 10 | 10.087 | 3.021 | 1.80182 / 46.71 | element 6, asphere |
| 11 | -50.831 | 0.1 | air | asphere |
| 12 | 10.914 | 2.3 | 1.8042 / 46.5 | element 7 |
| 13 | -50 | 0.35 | 1.76182 / 26.61 | element 8 |
| 14 | 5.955 | 1.5 | air |  |
| 15 | infinity | 0.954 | air | stop |
| 16 | -14.952 | 0.5 | 1.68893 / 31.16 | element 9, asphere |
| 17 | 7.518 | 2.945 | 1.7725 / 49.62 | element 10 |
| 18 | -10.704 | d18 | air |  |
| 19 | 11 | 1.842 | 1.76802 / 49.24 | element 11, asphere |
| 20 | 21.693 | d20 | air | asphere |
| 21 | infinity | 0.3 | 1.5168 / 64.2 | prism, filter or cover glass |
| 22 | infinity | 0.3 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.2 | prism, filter or cover glass |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1 | -4.21449E-05 | 1.31079E-06 | -1.4361E-08 | 5.3917E-11 |
| 5 | -0.078611 | -1.31693E-04 | 5.43423E-07 | 5.31644E-09 | 0 |
| 8 | 0.553358 | -7.23172E-05 | -5.48425E-07 | 0 | 0 |
| 9 | 6.963384 | -1.63105E-05 | -6.11432E-07 | -3.89687E-09 | 0 |
| 10 | -0.161661 | -7.52129E-05 | 8.99974E-07 | -6.46305E-09 | 0 |
| 11 | -11.384676 | 1.03903E-04 | 7.40714E-07 | -1.77027E-08 | 4.42512E-11 |
| 16 | 1.629933 | -2.60367E-04 | -7.94256E-06 | -7.19785E-08 | 0 |
| 19 | -1.906898 | 4.04856E-04 | -2.90833E-06 | 0 | 0 |
| 20 | -1 | 2.52105E-04 | -8.54981E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.47 | mm | 0.0219 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.31 | mm | 0.0372 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 15.6 | mm | 0.0709 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
