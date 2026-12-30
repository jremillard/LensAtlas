# Zoom lens, 9 elements, 38.9 to 150.7 mm, f/4.14 to 12.56

- lens: US6327100B1/example-5
- source: US6327100B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 150.7
- f_number: 4.14 to 12.56
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 6
aspheric surfaces. The focal length is 38.9 to 150.7 mm at f/4.14 to 12.56. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.14 | not given | 2 | 6.39422 | 7.062933 |
| 2 | 76.1 | 6.86 | not given | 7.713 | 3.00182 | 24.106096 |
| 3 | 150.7 | 12.56 | not given | 10.40671 | 0.95 | 58.736409 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.9969 | 2.977 | 1.48749 / 70.23 | element 1, asphere |
| 2 | -33.2193 | 0.95 | 1.79952 / 42.22 | element 2 |
| 3 | 98.1161 | d3 | air |  |
| 4 | -24.0737 | 0.9 | 1.788 / 47.37 | element 3, asphere |
| 5 | 113.4698 | 1.0752 | air |  |
| 6 | infinity | 0.7778 | air | stop |
| 7 | 39.8077 | 1.65 | 1.7552 / 27.51 | element 4, asphere |
| 8 | -21.6857 | 3.1669 | air |  |
| 9 | 40.742 | 1.05 | 1.84666 / 23.78 | element 5 |
| 10 | 10.7486 | 4.8299 | 1.48749 / 70.23 | element 6 |
| 11 | -12.2382 | d11 | air | asphere |
| 12 | -8.8842 | 1.1 | 1.788 / 47.37 | element 7, asphere |
| 13 | -1955.7589 | 5.52 | 1.84666 / 23.78 | element 8 |
| 14 | -15.6572 | 1.2399 | air | asphere |
| 15 | -12.7714 | 1.35 | 1.788 / 47.37 | element 9 |
| 16 | -103.1745 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.0535E-05 | 1.9296E-08 | 3.0475E-09 | -5.8121E-12 |
| 4 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 7 | 0 | -7.128E-05 | -4.1495E-07 | 2.306E-08 | -6.7226E-10 |
| 11 | 0 | 6.2665E-05 | -4.1609E-06 | 9.2323E-08 | -1.1671E-09 |
| 12 | 0 | 3.2589E-04 | -1.5702E-06 | 7.9979E-09 | 5.9805E-10 |
| 14 | 0 | 3.9093E-05 | -6.6786E-07 | 5.7562E-10 | 8.294E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 76.1 | mm | 0.304 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 150.7 | mm | 0.603 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.06 | mm | 0.0282 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.11 | mm | 0.0964 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.74 | mm | 0.235 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
