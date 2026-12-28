# Zoom lens, 9 elements, 5.17 to 24.38 mm, f/3.89 to 5.96

- lens: US8253845B2/example-8
- source: US8253845B2
- example: Example 8, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 24.38
- f_number: 3.89 to 5.96
- half_field_deg: 40.05 to 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 5.17 to 24.38 mm at f/3.89 to 5.96, with a
half field of 40.05 to 8.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 3.89 | 40.05 | 0.3 | 9.267 | 4.024 | 2.76 | 0.011548 |
| 2 | 11.23 | 4.64 | 18.45 | 5.533 | 3.112 | 3.94 | 5.49 | 0.014359 |
| 3 | 24.38 | 5.96 | 8.5 | 11.134 | 0.684 | 10.453 | 3.379 | 0.022289 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.2687 | 0.63 | 1.94595 / 17.98 | element 1 |
| 2 | 14.9997 | 2.26 | 1.83481 / 42.71 | element 2 |
| 3 | infinity | d3 | air |  |
| 4 | 266.4489 | 0.54 | 1.90366 / 31.32 | element 3 |
| 5 | 4.7142 | 1.61 | air |  |
| 6 | infinity | 0.51 | 1.834 / 37.16 | element 4 |
| 7 | 9.7205 | 0.1 | air |  |
| 8 | 6.8886 | 1.8 | 1.94595 / 17.98 | element 5 |
| 9 | 35.7702 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 3.5163 | 3.02 | 1.58913 / 61.14 | element 6 |
| 12 | -11.1646 | 0.5 | 1.92286 / 18.9 | element 7 |
| 13 | infinity | 0.2 | air |  |
| 14 | 5.0713 | 0.91 | 1.80348 / 40.44 | element 8, asphere |
| 15 | 3.2472 | d15 | air | asphere |
| 16 | 8.9999 | 1.8 | 1.62041 / 60.29 | element 9 |
| 17 | 35.1447 | d17 | air |  |
| 18 | infinity | 0.85 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | -2.22073552 | -3.64568136E-04 | -4.56755836E-03 | -4.21968912E-03 | 1.0092337E-03 | -2.0586232E-04 | -2.94607675E-04 | 9.25510785E-05 |
| 15 | -1.5332473 | 7.5937469E-04 | -2.79929469E-03 | 1.34133859E-03 | -3.94619875E-03 | 1.57094848E-03 | 3.72756223E-04 | -5.79770243E-04 |

| surface | A10 |
|---|---|
| 14 | -1.25516741E-05 |
| 15 | 1.62013671E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 11.23 | mm | 0.0449 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 24.38 | mm | 0.0975 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
