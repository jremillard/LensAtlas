# Zoom lens, 11 elements, 5.14 to 24.48 mm, f/4 to 6

- lens: US8243183B2/example-11
- source: US8243183B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 24.48
- f_number: 4 to 6
- half_field_deg: 41.41 to 8.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 11 elements
and 8 aspheric surfaces. The focal length is 5.14 to 24.48 mm at f/4 to 6, with a half field of
41.41 to 8.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.14 | 4 | 41.415 | 1.05 | 8.36 | 8.95 | 2.51 | 2.89 |
| 2 | 10.89 | 5.23 | 18.5 | 5.58 | 3.83 | 5.98 | 4.99 | 3.38 |
| 3 | 24.48 | 6 | 8.615 | 8.61 | 0.8 | 0.8 | 9.93 | 3.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.577 | 0.7 | 2.00069 / 25.46 | element 1 |
| 2 | 10.107 | 2.63 | air |  |
| 3 | infinity | 8.2 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.629 | 2.7 | 1.6935 / 53.21 | element 2, asphere |
| 6 | -12.7 | -0.5 | air | asphere |
| 7 | infinity | d7 | air |  |
| 8 | -12.6 | 0.7 | 1.7432 / 49.34 | element 3, asphere |
| 9 | 25.775 | 0.66 | air | asphere |
| 10 | -31.996 | 1.77 | 1.92286 / 20.88 | element 4 |
| 11 | -8.701 | 0.51 | 1.883 / 40.76 | element 5 |
| 12 | 3895.339 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 6.818 | 2.96 | 1.4965 / 81.61 | element 6, asphere |
| 15 | -10.365 | 0.2 | air | asphere |
| 16 | 14 | 3.12 | 1.497 / 81.54 | element 7 |
| 17 | -12.304 | 0.51 | 1.58144 / 40.75 | element 8 |
| 18 | 165.043 | 0.59 | air |  |
| 19 | 35.016 | 0.5 | 1.90366 / 31.32 | element 9 |
| 20 | 4.196 | 1.99 | 1.48749 / 70.23 | element 10 |
| 21 | 5.597 | d21 | air |  |
| 22 | 15.787 | 2.14 | 1.53071 / 55.6 | element 11, asphere |
| 23 | -26.494 | d23 | air | asphere |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 2.32602E-06 | -2.0741E-06 | 5.13596E-08 | -2.01584E-09 |
| 6 | 0 | 1.43481E-04 | -2.32589E-06 | 5.78628E-08 | -1.86857E-09 |
| 8 | 0 | 2.67289E-04 | -1.98193E-05 | 1.04623E-06 | -3.57176E-08 |
| 9 | 0 | -1.55209E-05 | -2.85525E-06 | 3.17794E-10 | -3.128E-08 |
| 14 | 0 | -5.8924E-04 | 5.7015E-07 | -2.5346E-07 | -3.95298E-10 |
| 15 | 0 | 3.80044E-04 | -4.63412E-07 | -1.046E-07 | 0 |
| 22 | 0 | 9.79349E-05 | 1.18E-05 | -3.62585E-06 | 1.18273E-07 |
| 23 | 0 | 2.5896E-04 | -4.95846E-06 | -3.22466E-06 | 1.14024E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.415 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 10.89 | mm | 0.0436 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.91 | mm | 0.0196 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 24.48 | mm | 0.0979 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.15 | mm | 0.0206 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
