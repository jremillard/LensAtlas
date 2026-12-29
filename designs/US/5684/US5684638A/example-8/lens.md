# Zoom lens, 6 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5684638A/example-8
- source: US5684638A
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 105
- f_number: 4.6 to 9.2
- half_field_deg: 29.6 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system having high zoom
ratio". It has 6 elements and 3 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to 9.2,
with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 15.371 | 9.539129 |
| 2 | 63 | 6.5 | 18.9 | 7.677 | 33.697027 |
| 3 | 105 | 9.2 | 11.6 | 3 | 74.272484 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.817 | 2 | 1.79952 / 42.24 | element 1 |
| 2 | 38.828 | 2.2 | air | asphere |
| 3 | 109.084 | 2 | 1.7725 / 49.66 | element 2 |
| 4 | 45.628 | 2.1 | air | asphere |
| 5 | 42.375 | 4 | 1.78472 / 25.68 | element 3 |
| 6 | 25.437 | 4.3 | 1.58913 / 61.18 | element 4 |
| 7 | -13.642 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -59.418 | 3 | 1.58423 / 30.49 | element 5, asphere |
| 10 | -28.815 | 4.8 | air |  |
| 11 | -11.609 | 1.8 | 1.72916 / 54.68 | element 6 |
| 12 | -59.818 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 7.8327E-05 | 5.2404E-07 | 3.889E-09 | 9.557E-11 |
| 4 | 0 | 1.0479E-05 | 1.4923E-07 | -2.4657E-09 | -5.4965E-12 |
| 9 | 0 | 4.255E-05 | 2.5721E-07 | 5.6118E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.5 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.7 | mm | 0.135 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.3 | mm | 0.297 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
