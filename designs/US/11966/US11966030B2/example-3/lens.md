# Zoom lens, 10 elements, 31.062 to 58.506 mm, f/5.76 to 5.77

- lens: US11966030B2/example-3
- source: US11966030B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.062 to 58.506
- f_number: 5.76 to 5.77
- half_field_deg: 44.6 to 24.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 10
elements and 2 aspheric surfaces. The focal length is 31.062 to 58.506 mm at f/5.76 to 5.77, with a
half field of 44.6 to 24.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 31.062 | 5.76 | 44.6 | 20.257 | 1 | 2.34 |
| 2 | 44.73 | 5.77 | 31.7 | 9.31 | 1.228 | 13.059 |
| 3 | 58.506 | 5.77 | 24.6 | 1.255 | 2.653 | 19.689 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.89184 | 1.694 | 1.92286 / 20.88 | element 1 |
| 2 | 19.97616 | 7.793 | air |  |
| 3 | -189.48592 | 1.26 | 1.497 / 81.61 | element 2 |
| 4 | 25.64305 | 4.941 | 1.963 / 24.11 | element 3 |
| 5 | 190.72948 | 4.157 | air |  |
| 6 | -55.4694 | 1 | 1.48749 / 70.44 | element 4 |
| 7 | -175.58702 | d7 | air |  |
| 8 | 16.13878 | 3.972 | 1.497 / 81.61 | element 5 |
| 9 | -65.6556 | 0.667 | air |  |
| 10 | infinity | 5.81 | air | stop |
| 11 | -62.5401 | 1.169 | 1.68948 / 31.02 | element 6, asphere |
| 12 | 145.82688 | 3.951 | air | asphere |
| 13 | -260.43747 | 2.949 | 1.497 / 81.61 | element 7 |
| 14 | -16.4796 | d14 | air |  |
| 15 | 30.04223 | 1.5 | 1.963 / 24.11 | element 8 |
| 16 | 20.80076 | 7.772 | air |  |
| 17 | -15.6642 | 1 | 1.6398 / 34.47 | element 9 |
| 18 | -32.85641 | d18 | air |  |
| 19 | -187.09863 | 3.671 | 1.92286 / 20.88 | element 10 |
| 20 | -81.25018 | 18.784 | air |  |
| 21 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.132 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | -2.3183977E-04 | 1.9868927E-06 | 3.4257964E-07 | 3.6614054E-07 | -3.5045121E-08 | -9.0930354E-10 | 1.4875183E-10 |
| 12 | 0 | -1.4214998E-04 | -2.9656599E-06 | 2.6194127E-06 | 2.4386812E-08 | -1.6384001E-08 | 2.2953942E-10 | 2.6214402E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.062 | mm | 0.124 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 21.795 | mm | 0.0872 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 44.73 | mm | 0.179 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 21.795 | mm | 0.0872 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 58.506 | mm | 0.234 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 21.795 | mm | 0.0872 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
