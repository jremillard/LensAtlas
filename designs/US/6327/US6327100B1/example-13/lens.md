# Zoom lens, 9 elements, 38.875 to 170.505 mm, f/5.4 to 15

- lens: US6327100B1/example-13
- source: US6327100B1
- example: Example 13, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.875 to 170.505
- f_number: 5.4 to 15
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 6
aspheric surfaces. The focal length is 38.875 to 170.505 mm at f/5.4 to 15. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 38.875 | 5.401 | not given | 2 | 3.62892 | 6.7106 | 7.182453 |
| 2 | 76 | 9.19 | not given | 7.19289 | 2.63768 | 4.14546 | 24.378449 |
| 3 | 170.505 | 14.996 | not given | 16.38487 | 4.16286 | 0.65343 | 53.067974 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.5596 | 2.5556 | 1.497 / 81.54 | element 1, asphere |
| 2 | -30.3701 | 0.1 | air |  |
| 3 | -30.7258 | 1 | 1.788 / 47.37 | element 2 |
| 4 | 102.1466 | d4 | air |  |
| 5 | -28.3624 | 0.8475 | 1.788 / 47.37 | element 3, asphere |
| 6 | 34.6645 | 1.1855 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 30.498 | 0.8234 | 1.72825 / 28.46 | element 4, asphere |
| 9 | -24.0049 | d9 | air |  |
| 10 | 47.4414 | 0.7786 | 1.80518 / 25.42 | element 5 |
| 11 | 11.8417 | 4 | 1.48749 / 70.23 | element 6 |
| 12 | -9.8436 | d12 | air | asphere |
| 13 | -8.3684 | 0.7 | 1.788 / 47.37 | element 7, asphere |
| 14 | 68.8908 | 0.1 | air |  |
| 15 | 68.9885 | 3.7 | 1.84666 / 23.78 | element 8 |
| 16 | -20.6437 | 3.8 | air | asphere |
| 17 | -9.8902 | 0.77 | 1.788 / 47.37 | element 9 |
| 18 | -21.7642 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.5822E-06 | -7.2087E-08 | 3.9598E-09 | -3.9823E-11 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 8 | 0 | -8.9744E-05 | -2.1252E-06 | 2.0142E-07 | -8.101E-09 |
| 12 | 0 | 7.5275E-05 | -4.368E-07 | -2.7804E-08 | 4.7168E-10 |
| 13 | 0 | 3.9428E-04 | 2.6694E-06 | -6.1052E-08 | 1.5157E-09 |
| 16 | 0 | 2.934E-05 | 1.0814E-07 | -1.0943E-08 | 6.8944E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.875 | mm | 0.155 | printed | lens table of Example 13 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.183 | mm | 0.0287 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 76 | mm | 0.304 | printed | lens table of Example 13 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.38 | mm | 0.0975 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 170.505 | mm | 0.682 | printed | lens table of Example 13 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.073 | mm | 0.212 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
