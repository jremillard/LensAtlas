# Zoom lens, 13 elements, 4.3 to 208 mm, f/2.87 to 7.07

- lens: US9069156B2/example-2
- source: US9069156B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 208
- f_number: 2.87 to 7.07
- half_field_deg: 37.77 to 1.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 4 aspheric surfaces. The focal length is 4.3 to 208 mm at f/2.87
to 7.07, with a half field of 37.77 to 1.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.3 | 2.87 | 37.77 | 0.78 | 34.26 | 10.24 | 7.62 | 9.57 |
| 2 | 13.3 | 5 | 16.25 | 17.7 | 13.22 | 3.39 | 9.38 | 18.6 |
| 3 | 208 | 7.07 | 1.07 | 63.2 | 0.9 | -0.5 | 33.52 | 9.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.898 | 1 | 1.834 / 37.2 | element 1 |
| 2 | 51.355 | 5.65 | 1.43875 / 94.9 | element 2 |
| 3 | -146.583 | 0.18 | air |  |
| 4 | 44.384 | 3.6 | 1.59282 / 68.6 | element 3 |
| 5 | 180.112 | d5 | air |  |
| 6 | 330.723 | 0.7 | 1.883 / 40.8 | element 4, asphere |
| 7 | 8.391 | 4.69 | air | asphere |
| 8 | -36.639 | 0.5 | 1.804 / 46.6 | element 5 |
| 9 | 29.17 | 0.2 | air |  |
| 10 | 16.884 | 2 | 1.94595 / 18 | element 6 |
| 11 | 84.719 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.061 | 3.05 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -71.895 | 2.21 | air | asphere |
| 15 | 26.902 | 0.5 | 1.64769 / 33.8 | element 8 |
| 16 | 12.571 | 0.36 | air |  |
| 17 | 21.417 | 0.5 | 1.804 / 46.6 | element 9 |
| 18 | 8.405 | 2.5 | 1.456 / 90.3 | element 10 |
| 19 | -25.249 | 0.3 | air |  |
| 20 | -273.798 | 0.5 | 1.43875 / 94.9 | element 11 |
| 21 | 46.826 | d21 | air |  |
| 22 | 24.63 | 2.5 | 1.7495 / 35.3 | element 12 |
| 23 | -27.309 | 0.5 | 1.94595 / 18 | element 13 |
| 24 | -144.5 | d24 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -17518.7 | 1.82087E-05 | 2.83972E-07 | -7.97912E-09 | 4.09945E-11 | 2.2122E-14 |
| 7 | 0.120528 | -7.55082E-05 | 1.39022E-06 | -4.15841E-09 | -7.59217E-10 | -2.97367E-12 |
| 13 | -0.158517 | -2.35006E-05 | -4.60642E-07 | 3.315E-09 | 2.62605E-10 | 0 |
| 14 | 90.3683 | 1.28628E-04 | 2.76898E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.3 | mm | 0.0532 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 19.43 | mm | 0.0777 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 208 | mm | 0.832 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.43 | mm | 0.104 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
