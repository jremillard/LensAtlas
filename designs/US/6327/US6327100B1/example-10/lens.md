# Zoom lens, 9 elements, 38.9 to 131 mm, f/4.54 to 11.74

- lens: US6327100B1/example-10
- source: US6327100B1
- example: Example 10, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 131
- f_number: 4.54 to 11.74
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 5
aspheric surfaces. The focal length is 38.9 to 131 mm at f/4.54 to 11.74. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.539 | not given | 1.7 | 4.77702 | 5.62694 | 7.130433 |
| 2 | 72.127 | 7.253 | not given | 8.10722 | 4.29345 | 2.00553 | 23.328753 |
| 3 | 131 | 11.736 | not given | 12.29582 | 0.7 | 0.95 | 55.79084 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3955 | 2 | 1.497 / 81.54 | element 1, asphere |
| 2 | 149.3462 | 0.1 | air |  |
| 3 | -184.3987 | 1 | 1.788 / 47.37 | element 2 |
| 4 | 48.1818 | d4 | air |  |
| 5 | 39.7315 | 1.35 | 1.61772 / 49.81 | element 3, asphere |
| 6 | -19.8503 | 0.1 | air |  |
| 7 | -19.4178 | 0.8888 | 1.788 / 47.37 | element 4 |
| 8 | -107.9985 | 0.9242 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 64.0102 | 0.777 | 1.8044 / 39.59 | element 5 |
| 11 | 11.5871 | 5.029 | 1.57135 / 52.95 | element 6 |
| 12 | -15.0152 | d12 | air | asphere |
| 13 | -10.0699 | 0.75 | 1.6968 / 55.53 | element 7, asphere |
| 14 | -59.1291 | 0.1 | air |  |
| 15 | -59.1293 | 3.7 | 1.84666 / 23.78 | element 8 |
| 16 | -20.867 | 1.577 | air |  |
| 17 | -12.6393 | 1.1 | 1.7725 / 49.6 | element 9, asphere |
| 18 | -49.8003 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.5635E-06 | 8.0737E-08 | -2.7849E-09 | 4.147E-11 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 12 | 0 | 9.7423E-05 | -6.7565E-08 | 7.1568E-09 | -7.8485E-11 |
| 13 | 0 | 1.8346E-04 | 3.8923E-07 | 7.6107E-09 | -8.7159E-11 |
| 17 | 0 | 2.9258E-05 | 4.9354E-07 | -2.8024E-09 | 3.863E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 72.127 | mm | 0.289 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.13 | mm | 0.0285 | printed | lens table of Example 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.328 | mm | 0.0933 | printed | lens table of Example 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.778 | mm | 0.223 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A4 of surface 5: the patent prints -2.0608 x 10^-6 here. Surfaces 1 and 5 have the same terms in
  almost all of its examples, and there A4 is -2.0608 x 10^-5. With that value real rays focus
  thirteen times better at all three positions.
