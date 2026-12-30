# Zoom lens, 8 elements, 25.82 to 48.7 mm, f/3.9 to 7.3

- lens: US5280390A/example-7
- source: US5280390A
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.82 to 48.7
- f_number: 3.9 to 7.3
- half_field_deg: 39.4 to 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 25.82 to 48.7 mm at f/3.9 to 7.3, with a half field of 39.4
to 24.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.1185 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 25.82 | 3.9 | 39.4 | 8.5 | 8.69528 |
| 2 | 48.7 | 7.3 | 24.3 | 1.973 | 36.535811 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 238.699 | 1.7 | 1.73077 / 40.5 | element 1 |
| 2 | 10.401 | 3.177 | air | asphere |
| 3 | 17.035 | 5.1 | 1.68893 / 31.1 | element 2 |
| 4 | 638.388 | 4.466 | air |  |
| 5 | 20.575 | 3.746 | 1.48749 / 70.2 | element 3 |
| 6 | -9.248 | 1.37 | 1.84666 / 23.8 | element 4 |
| 7 | -13.285 | 2.237 | air |  |
| 8 | -18.548 | 1.4 | 1.58913 / 61.2 | element 5 |
| 9 | -14.433 | d9 | air | asphere |
| 10 | -18.92 | 2.374 | 1.80518 / 25.4 | element 6 |
| 11 | -13.583 | 3.826 | air |  |
| 12 | -10.918 | 1.35 | 1.834 / 37.2 | element 7 |
| 13 | -21.742 | 1.101 | air |  |
| 14 | -17.036 | 1.4 | 1.834 / 37.2 | element 8 |
| 15 | -48.906 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 2.1526709E-05 | 1.5131036E-07 | 2.7716102E-09 |
| 9 | 0 | 7.3223433E-05 | 6.8860501E-07 | -7.8205791E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.82 | mm | 0.103 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.69 | mm | 0.0348 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 48.7 | mm | 0.195 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.52 | mm | 0.146 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint: A4 of surface 2 is printed with a minus sign, -2.1526709E-05. With it the light on the
  axis does not come to a sharp focus (rms radius 0.021 and 0.051 at the two positions), with a plus
  sign it does (0.005 and 0.003). Example 6, nearly the same lens, has a plus sign there.
- Stop: the text says that it is between the cemented lens and the positive lens of the second half
  of the first group.
