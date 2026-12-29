# Zoom lens, 8 elements, 38.897 to 131.1 mm, f/4.33 to 11.8

- lens: US6327100B1/example-25
- source: US6327100B1
- example: Example 25, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.897 to 131.1
- f_number: 4.33 to 11.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 5
aspheric surfaces. The focal length is 38.897 to 131.1 mm at f/4.33 to 11.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d7 | d10 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.897 | 4.333 | not given | 0.37017 | 2 | 1.33156 | 9 | 7.082689 |
| 2 | 73 | 7.128 | not given | 1.51923 | 9.46621 | 0.70578 | 3.66752 | 26.714671 |
| 3 | 131.1 | 11.802 | not given | 1.70067 | 15.38094 | 0.555 | 0.95 | 59.150868 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.7061 | 3.05 | 1.51633 / 64.14 | element 1, asphere |
| 2 | -158.1131 | d2 | air |  |
| 3 | -60.6963 | 1 | 1.79952 / 42.22 | element 2 |
| 4 | 35.1034 | d4 | air |  |
| 5 | -28.5115 | 1.0933 | 1.497 / 81.54 | element 3, asphere |
| 6 | -49.4509 | 0.7993 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 17.3966 | 5.5443 | 1.84666 / 23.78 | element 4 |
| 9 | 10.4518 | 5.8476 | 1.53996 / 59.46 | element 5 |
| 10 | -16.8542 | d10 | air | asphere |
| 11 | -13.928 | 0.5 | 1.7725 / 49.6 | element 6, asphere |
| 12 | -159.6178 | 0.2675 | air |  |
| 13 | -86.9727 | 3.3785 | 1.80518 / 25.42 | element 7 |
| 14 | -17.086 | 1.3667 | air |  |
| 15 | -12.5327 | 1.5 | 1.6968 / 55.53 | element 8, asphere |
| 16 | -101.4662 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.6416E-06 | 2.9459E-08 | 4.7002E-10 | -2.3451E-12 |
| 5 | 0 | -2.0608E-05 | -5.3538E-07 | 1.098E-08 | -1.4641E-10 |
| 10 | 0 | 8.7152E-05 | 1.2204E-08 | -3.1142E-09 | 4.7041E-11 |
| 11 | 0 | 8.4612E-05 | 5.5309E-07 | -7.3453E-09 | -1.4465E-11 |
| 15 | 0 | 3.1681E-05 | -9.7381E-08 | 9.2552E-10 | 3.5899E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.897 | mm | 0.156 | printed | lens table of Example 25 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.083 | mm | 0.0283 | printed | lens table of Example 25 in text.md |
| f_2 | focal length | position 2 | 73 | mm | 0.292 | printed | lens table of Example 25 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.715 | mm | 0.107 | printed | lens table of Example 25 in text.md |
| f_3 | focal length | position 3 | 131.1 | mm | 0.524 | printed | lens table of Example 25 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.151 | mm | 0.237 | printed | lens table of Example 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
