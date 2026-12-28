# Zoom lens, 8 elements, 6.34 to 18.08 mm, f/1.96 to 3.56

- lens: US7817352B2/embodiment-10
- source: US7817352B2
- example: Embodiment 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.34 to 18.08
- f_number: 1.96 to 3.56
- half_field_deg: 36.69 to 13.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 8 elements and 6 aspheric surfaces. The focal length is 6.34 to 18.08 mm at f/1.96 to 3.56, with
a half field of 36.69 to 13.71 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 6.34 | 1.96 | 36.69 | 14 | 7.59 | 0.505983 |
| 2 | 10.72 | 2.56 | 22.56 | 5.92 | 11.45 | 0.507914 |
| 3 | 18.08 | 3.56 | 13.71 | 1.15 | 17.93 | 0.529106 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.462 | 0.73 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 5.886 | 3.15 | air | asphere |
| 3 | 10.18 | 1.74 | 1.80518 / 25.46 | element 2 |
| 4 | 33.752 | 1.57 | air |  |
| 5 | -10.151 | 0.6 | 1.713 / 53.93 | element 3 |
| 6 | -43.539 | d6 | air |  |
| 7 | 9.569 | 1.96 | 1.48749 / 70.45 | element 4, stop |
| 8 | -169.263 | 0.1 | air |  |
| 9 | 6.063 | 2.3 | 1.497 / 81.61 | element 5, asphere |
| 10 | 251.755 | 0.27 | air | asphere |
| 11 | 9.793 | 0.44 | 2.1312 / 24.07 | element 6 |
| 12 | 5.562 | 2 | air |  |
| 13 | -29.901 | 1.19 | 1.58144 / 40.89 | element 7 |
| 14 | -9.099 | d14 | air |  |
| 15 | -28.509 | 0.77 | 1.80139 / 45.45 | element 8, asphere |
| 16 | -100 | 0.5 | air | asphere |
| 17 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 18 | infinity | 0.64 | air |  |
| 19 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 9.57722E-04 | -6.34113E-05 | 2.14801E-06 | -3.421E-08 | 2.15103E-10 |
| 2 | 0 | 7.56659E-04 | -6.70163E-05 | 1.68608E-07 | 7.76286E-08 | -1.91822E-09 |
| 9 | 0 | -1.40806E-04 | 3.06302E-06 | -1.81087E-07 | 3.31558E-09 | 0 |
| 10 | 0 | 9.68134E-04 | -3.49836E-06 | -7.95269E-08 | 5.61073E-09 | 0 |
| 15 | 0 | -2.91282E-03 | 3.46542E-04 | -1.0658E-05 | 0 | 0 |
| 16 | 0 | -3.01357E-03 | 2.99577E-04 | -4.82336E-06 | -1.55216E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.34 | mm | 0.0254 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 10.72 | mm | 0.0429 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 18.08 | mm | 0.0723 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms, stop.
