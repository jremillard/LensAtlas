# Zoom lens, 8 elements, 38.9 to 131.001 mm, f/4.84 to 12.07

- lens: US6327100B1/example-22
- source: US6327100B1
- example: Example 22, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 131.001
- f_number: 4.84 to 12.07
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 5
aspheric surfaces. The focal length is 38.9 to 131.001 mm at f/4.84 to 12.07. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.836 | not given | 2 | 0.6 | 9.04323 | 7.257113 |
| 2 | 68 | 7.311 | not given | 6.01171 | 1.02474 | 4.57222 | 23.15877 |
| 3 | 131.001 | 12.073 | not given | 9.49632 | 1.39939 | 0.95 | 56.071113 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.2486 | 2.5 | 1.51633 / 64.14 | element 1, asphere |
| 2 | -47.0932 | 0.1 | air |  |
| 3 | -49.756 | 1 | 1.8061 / 40.92 | element 2 |
| 4 | 49.0566 | d4 | air |  |
| 5 | -21.6874 | 1.1168 | 1.788 / 47.37 | element 3, asphere |
| 6 | -38.6082 | 0.8149 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 21.642 | 3.1231 | 1.7725 / 49.6 | element 4 |
| 9 | 10.3018 | 3.4298 | 1.51633 / 64.14 | element 5 |
| 10 | -16.0625 | d10 | air | asphere |
| 11 | -8.3804 | 0.85 | 1.788 / 47.37 | element 6, asphere |
| 12 | -21.7095 | 0.11 | air |  |
| 13 | -23.7221 | 3.25 | 1.84666 / 23.78 | element 7 |
| 14 | -13.9829 | 0.9255 | air |  |
| 15 | -11.4447 | 1 | 1.741 / 52.64 | element 8, asphere |
| 16 | -32.3585 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.9054E-06 | -7.8075E-08 | 4.0479E-09 | -2.5101E-11 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 10 | 0 | 7.6068E-05 | 1.4543E-07 | -1.3692E-07 | 4.8791E-09 |
| 11 | 0 | 1.8989E-04 | -1.7894E-06 | 8.8543E-08 | -9.3587E-10 |
| 15 | 0 | 1.5988E-06 | 8.3859E-07 | -9.6874E-09 | 1.1964E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 22 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.257 | mm | 0.029 | printed | lens table of Example 22 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Example 22 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.159 | mm | 0.0926 | printed | lens table of Example 22 in text.md |
| f_3 | focal length | position 3 | 131.001 | mm | 0.524 | printed | lens table of Example 22 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.072 | mm | 0.224 | printed | lens table of Example 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
