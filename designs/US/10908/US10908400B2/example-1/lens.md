# Zoom lens, 9 elements, 2.25 to 12.04 mm, f/1.44 to 2.58

- lens: US10908400B2/example-1
- source: US10908400B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.25 to 12.04
- f_number: 1.44 to 2.58
- half_field_deg: 40.5 to 7.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens, image pickup apparatus including
the same, and control device for the same". It has 9 elements and 2 aspheric surfaces. The focal
length is 2.25 to 12.04 mm at f/1.44 to 2.58, with a half field of 40.5 to 7.3 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.25 | 1.44 | 40.5 | 1.06 | 11.09 | 4.94 | 1.77 |
| 2 | 7.12 | 2.01 | 12.2 | 9.18 | 2.97 | 2.97 | 3.74 |
| 3 | 12.04 | 2.58 | 7.3 | 10.74 | 1.4 | 1 | 5.71 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.341 | 3.81 | 1.7725 / 49.6 | element 1 |
| 2 | -81.033 | 0.6 | 1.95906 / 17.5 | element 2 |
| 3 | 494.995 | d3 | air |  |
| 4 | -144.031 | 0.4 | 2.001 / 29.1 | element 3 |
| 5 | 4.864 | 2.2 | air |  |
| 6 | -14.518 | 0.35 | 1.7725 / 49.6 | element 4 |
| 7 | 16.027 | 0.48 | air |  |
| 8 | 12.802 | 1.35 | 1.95906 / 17.5 | element 5 |
| 9 | -59.102 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 4.58 | 2.13 | 1.58313 / 59.4 | element 6, asphere |
| 12 | -16.321 | 0.15 | air | asphere |
| 13 | 5.039 | 1.72 | 1.497 / 81.5 | element 7 |
| 14 | 27.781 | 0.4 | 2.00069 / 25.5 | element 8 |
| 15 | 3.26 | 0.47 | air |  |
| 16 | 6.829 | 1.19 | 1.6968 / 55.5 | element 9 |
| 17 | -17.276 | d17 | air |  |
| 18 | infinity | 1.1 | 1.51 / 60 |  |
| 19 | infinity | 1.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -1.29709E-03 | 1.32144E-05 | -1.02709E-05 | 6.43379E-07 | -4.25073E-08 |
| 12 | 0 | 4.56386E-04 | 5.69296E-06 | -5.33974E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.25 | mm | 0.009 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.5 deg, position 1 | 1.58 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.12 | mm | 0.0285 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.27 | mm | 0.0251 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 12.04 | mm | 0.0482 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.23 | mm | 0.0329 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
