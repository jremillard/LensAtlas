# Zoom lens, 7 elements, 5.5 to 55.5 mm, f/3.55 to 5.77

- lens: US8964304B2/example-3
- source: US8964304B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.5 to 55.5
- f_number: 3.55 to 5.77
- half_field_deg: 31.23 to 3.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 7 elements and 6 aspheric surfaces. The focal length is 5.5 to 55.5 mm at
f/3.55 to 5.77, with a half field of 31.23 to 3.99 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 3.55 | 31.23 | 0.86 | 17.55 | 4.14 | 6.91 |
| 2 | 8.3 | 4 | 25.03 | 3.03 | 11.23 | 4.41 | 8.61 |
| 3 | 25.74 | 5.01 | 8.56 | 16.83 | 3.2 | 6.56 | 11.65 |
| 4 | 55.5 | 5.77 | 3.99 | 24.72 | 0.2 | 16.23 | 5.3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.101 | 0.3 | 2.04632 / 24.6 | element 1 |
| 2 | 17.257 | 0.08 | air |  |
| 3 | 17.677 | 1.85 | 1.82103 / 51.1 | element 2 |
| 4 | 218.206 | d4 | air |  |
| 5 | -45.88 | 0.25 | 2.04923 / 39.2 | element 3, asphere |
| 6 | 5.373 | 0.58 | air | asphere |
| 7 | 7.324 | 1.29 | 2.18622 / 20.7 | element 4 |
| 8 | 17.667 | d8 | air |  |
| 9 | 3.616 | 0.87 | 1.74782 / 62.9 | element 5, asphere |
| 10 | 22.735 | 0.15 | air | asphere |
| 11 | 4.382 | 0.35 | 2.00069 / 25.5 | element 6 |
| 12 | 2.762 | 0.8 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 22.197 | 0.75 | 1.75501 / 51.2 | element 7, asphere |
| 15 | -78.832 | d15 | air | asphere |
| 16 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 0 | 0 | 3.43665E-07 | 0 | -6.54976E-08 | 1.23544E-09 |
| 6 | -0.659011 | -1.9629E-04 | 3.54302E-04 | -1.40048E-04 | 4.63082E-05 | -6.26649E-06 | 4.99993E-07 | -2.85268E-08 |
| 9 | -0.469289 | 0 | 4.80005E-04 | 0 | 2.84921E-05 | 0 | 4.53903E-06 | 3.26745E-06 |
| 10 | 0 | 0 | 6.42311E-04 | 0 | -4.24644E-05 | 0 | 2.98591E-05 | 0 |
| 14 | 11.4452 | -2.36926E-04 | -1.55084E-05 | 0 | 8.79116E-06 | 0 | -6.71301E-07 | 1.50625E-08 |
| 15 | 0 | 0 | 8.64915E-05 | 0 | 1.85921E-06 | 0 | 0 | 0 |

| surface | A12 |
|---|---|
| 5 | 0 |
| 6 | 6.48616E-10 |
| 9 | 0 |
| 10 | 0 |
| 14 | 0 |
| 15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.95 | mm | 0.0318 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.64 | mm | 0.0386 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 25.74 | mm | 0.103 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.69 | mm | 0.0508 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 55.5 | mm | 0.222 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 6.34 | mm | 0.0278 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
