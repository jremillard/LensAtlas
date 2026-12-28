# Zoom lens, 11 elements, 4.11 to 19.41 mm, f/3.63 to 6.42

- lens: US10126523B2/embodiment-4
- source: US10126523B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.11 to 19.41
- f_number: 3.63 to 6.42
- half_field_deg: 36.13 to 8.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 7 aspheric surfaces. The focal length is 4.11 to 19.41 mm at
f/3.63 to 6.42, with a half field of 36.13 to 8.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.11 | 3.63 | 36.13 | 0.3 | 4.39 | 4.97 | 2.88 | 1.53 |
| 2 | 9.09 | 4.95 | 18.26 | 3.09 | 2.18 | 2.22 | 2.58 | 4 |
| 3 | 19.41 | 6.42 | 8.79 | 5.89 | 0.3 | 0.08 | 1.35 | 6.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.388 | 0.3 | 2.00069 / 25.5 | element 1 |
| 2 | 5.762 | 0.9 | air |  |
| 3 | infinity | 5 | 2.001 / 29.1 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 7.127 | 1.8 | 1.62263 / 58.2 | element 2, asphere |
| 6 | -8.2 | d6 | air | asphere |
| 7 | -7.049 | 0.3 | 1.85135 / 40.1 | element 3, asphere |
| 8 | 6.645 | 0.28 | air | asphere |
| 9 | -58.253 | 0.3 | 1.883 / 40.8 | element 4 |
| 10 | 6.064 | 1 | 1.89286 / 20.4 | element 5 |
| 11 | -31.609 | d11 | air |  |
| 12 | 8.526 | 0.8 | 1.4971 / 81.6 | element 6, asphere |
| 13 | 896.594 | 0 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.863 | 2.1 | 1.55332 / 71.7 | element 7, asphere |
| 16 | -13.251 | 2.58 | air |  |
| 17 | 11.427 | 2.3 | 1.497 / 81.5 | element 8 |
| 18 | -5.084 | 0.3 | 2.00272 / 19.3 | element 9 |
| 19 | -9.999 | d19 | air |  |
| 20 | -16.745 | 1.7 | 1.76182 / 26.5 | element 10 |
| 21 | -4.301 | 0.3 | 1.85135 / 40.1 | element 11 |
| 22 | 17.954 | d22 | air | asphere |
| 23 | infinity | 0.25 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -4.65364E-04 | -1.8904E-05 | 8.5768E-07 |
| 6 | 0 | 3.25584E-04 | 0 | 0 |
| 7 | 0 | 7.91545E-04 | 0 | 0 |
| 8 | 0 | -1.06421E-03 | -1.65978E-04 | 3.57188E-05 |
| 12 | 0 | -5.99235E-04 | -6.37234E-05 | 6.42978E-06 |
| 15 | 0 | -2.25397E-04 | 1.50714E-05 | -5.0185E-07 |
| 22 | 0 | 6.11527E-04 | 6.28369E-05 | -3.97754E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.11 | mm | 0.0164 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.19 | mm | 0.00876 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.09 | mm | 0.0364 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.66 | mm | 0.0186 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 19.41 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.12 | mm | 0.0285 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
