# Zoom lens, 8 elements, 38 to 104.035 mm, f/6.75 to 15.8

- lens: US6327100B1/example-19
- source: US6327100B1
- example: Example 19, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 104.035
- f_number: 6.75 to 15.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 4
aspheric surfaces. The focal length is 38 to 104.035 mm at f/6.75 to 15.8. The table gives 3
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

| position | focal length | F-number | half field (deg) | d3 | d6 | d9 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 38 | 6.746 | not given | 2 | 0.63101 | 7.83743 | 8.003675 |
| 2 | 70.975 | 11.983 | not given | 3.43786 | 1.96829 | 3.43691 | 30.279406 |
| 3 | 104.035 | 15.801 | not given | 6.16123 | 0.7 | 1.55072 | 51.792195 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.9613 | 2.75 | 1.48749 / 70.23 | element 1, asphere |
| 2 | -42.4257 | 1 | 1.788 / 47.37 | element 2 |
| 3 | 22.6076 | d3 | air |  |
| 4 | -9.1654 | 1.2378 | 1.80518 / 25.42 | element 3 |
| 5 | -9.7747 | 0.6128 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 11.7299 | 0.55 | 1.7725 / 49.6 | element 4 |
| 8 | 6.6769 | 2.9797 | 1.53996 / 59.46 | element 5 |
| 9 | 530.414 | d9 | air | asphere |
| 10 | -7.9278 | 1.1 | 1.788 / 47.37 | element 6, asphere |
| 11 | -28.7936 | 0.1 | air |  |
| 12 | -32.679 | 2.54 | 1.72151 / 29.23 | element 7 |
| 13 | -13.8121 | 1.3496 | air |  |
| 14 | -10.7456 | 1.1 | 1.72916 / 54.68 | element 8, asphere |
| 15 | -19.0477 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.303E-06 | -1.4892E-06 | 8.6811E-08 | -1.1354E-09 |
| 9 | 0 | 1.5717E-04 | 4.3159E-06 | -8.1577E-07 | 2.4927E-08 |
| 10 | 0 | 4.1125E-05 | 1.801E-06 | -4.585E-08 | 2.1417E-09 |
| 14 | 0 | 8.8083E-05 | 5.1072E-07 | -3.1372E-09 | 2.605E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 19 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.004 | mm | 0.032 | printed | lens table of Example 19 in text.md |
| f_2 | focal length | position 2 | 70.975 | mm | 0.284 | printed | lens table of Example 19 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.28 | mm | 0.121 | printed | lens table of Example 19 in text.md |
| f_3 | focal length | position 3 | 104.035 | mm | 0.416 | printed | lens table of Example 19 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.793 | mm | 0.207 | printed | lens table of Example 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
