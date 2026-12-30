# Zoom lens, 5 elements, 39.38 to 67.47 mm, f/6.44 to 11.03

- lens: US5786945A/example-6
- source: US5786945A
- example: Example 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.38 to 67.47
- f_number: 6.44 to 11.03
- half_field_deg: 28.04 to 17.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 39.38 to 67.47 mm at f/6.44 to 11.03, with a half field of
28.04 to 17.74 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 39.38 | 6.44 | 28.04 | 10.534 | 9.18882 |
| 2 | 51.47 | 8.41 | 22.55 | 6.113 | 21.627425 |
| 3 | 67.47 | 11.03 | 17.74 | 2.7 | 38.080365 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.8751 | 1 | 1.58423 / 30.49 | element 1 |
| 2 | 182.923 | 0.2 | air | asphere |
| 3 | 26.6331 | 5.7131 | 1.51633 / 64.15 | element 2 |
| 4 | -38.5448 | 0.6 | air |  |
| 5 | -108.4731 | 5.5936 | 1.49241 / 57.66 | element 3 |
| 6 | -15.5471 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -157.5688 | 2 | 1.49241 / 57.66 | element 4, asphere |
| 9 | -291.5649 | 6.9244 | air |  |
| 10 | -8.7684 | 3.0719 | 1.49241 / 57.66 | element 5 |
| 11 | -25.2136 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 8.2035E-05 | 3.1574E-07 | 2.4491E-09 | 2.283E-11 |
| 8 | 0 | 6.8982E-05 | 8.1112E-07 | -6.4267E-09 | 1.1991E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.38 | mm | 0.158 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.189 | mm | 0.0368 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 51.47 | mm | 0.206 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.629 | mm | 0.0865 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 67.47 | mm | 0.27 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.081 | mm | 0.152 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
