# Zoom lens, 8 elements, 6.46 to 18.7 mm, f/3.37 to 6

- lens: US7859765B2/example-9
- source: US7859765B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.7
- f_number: 3.37 to 6
- half_field_deg: 34.02 to 11.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 7 aspheric surfaces. The focal length is 6.46 to 18.7 mm at f/3.37
to 6, with a half field of 34.02 to 11.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.37 | 34.025 | 0.4 | 12.29 | 10.2 | 1.01 |
| 2 | 10.9 | 4.36 | 19.125 | 3.66 | 4.78 | 10.73 | 4.73 |
| 3 | 18.7 | 6 | 11.055 | 0.99 | 0.6 | 11.34 | 10.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.90366 / 31.32 | element 1 |
| 2 | 9.671 | 1.3 | air | asphere |
| 3 | infinity | 6.1 | 1.883 / 40.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 49.879 | 1.5 | 1.80139 / 45.45 | element 2, asphere |
| 6 | -19.966 | d6 | air | asphere |
| 7 | -17.951 | 0.8 | 1.883 / 40.76 | element 3 |
| 8 | 8.378 | 1.54 | 1.82114 / 24.06 | element 4 |
| 9 | -305.609 | d9 | air | asphere |
| 10 | infinity | -0.5 | air | stop |
| 11 | 6.506 | 2.3 | 1.883 / 40.8 | element 5, asphere |
| 12 | 8 | 1 | air | asphere |
| 13 | 16.763 | 2.5 | 1.60738 / 56.81 | element 6 |
| 14 | -5.076 | 0.6 | 1.92286 / 20.88 | element 7 |
| 15 | -9.625 | d15 | air |  |
| 16 | -4.863 | 1 | 1.497 / 81.54 | element 8, asphere |
| 17 | -7 | d17 | air |  |
| 18 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 19 | infinity | 0.27 | air |  |
| 20 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.024 | 1.70072E-04 | 5.04323E-06 | 1.47597E-07 | -1.76747E-09 |
| 5 | 0 | 3.90268E-04 | -9.13537E-06 | 1.67246E-06 | 0 |
| 6 | 0 | 2.39852E-04 | -1.57725E-05 | 1.97072E-06 | 0 |
| 9 | 0 | -6.51307E-05 | 1.28635E-05 | -1.34323E-06 | 5.12631E-08 |
| 11 | 0 | 1.4169E-04 | 2.43034E-06 | 6.60052E-07 | 0 |
| 12 | 0 | 7.51383E-04 | -4.90855E-06 | 3.96495E-06 | -8.30497E-08 |
| 16 | 0 | 3.49376E-04 | 3.80029E-07 | 1.98719E-06 | -5.63213E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.18 | mm | 0.00872 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.025 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 18.7 | mm | 0.0748 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.14 | mm | 0.0486 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
