# Zoom lens, 12 elements, 5.07 to 17.8 mm, f/3.56 to 5.02

- lens: US8270090B2/example-1
- source: US8270090B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 17.8
- f_number: 3.56 to 5.02
- half_field_deg: 40.45 to 11.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 12 elements and 6 aspheric surfaces. The focal length is 5.07 to 17.8 mm at
f/3.56 to 5.02, with a half field of 40.45 to 11.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.56 | 40.455 | 0.5 | 11.94 | 5.37 | 1.51 |
| 2 | 9.4 | 4.52 | 22.44 | 7.19 | 5.25 | 3.89 | 2.99 |
| 3 | 17.8 | 5.02 | 11.93 | 11.94 | 0.5 | 2.05 | 4.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.019 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 9.776 | 2 | air |  |
| 3 | infinity | 8.2 | 2.00069 / 25.46 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 15.93 | 2.83 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -20.949 | 0.5 | 1.92286 / 20.88 | element 3, asphere |
| 7 | -21.297 | d7 | air | asphere |
| 8 | 49.723 | 0.5 | 1.883 / 40.76 | element 4 |
| 9 | 7.369 | 1.21 | air |  |
| 10 | -18.724 | 0.45 | 1.883 / 40.76 | element 5 |
| 11 | 8.949 | 1.03 | 1.92286 / 20.88 | element 6 |
| 12 | 5779.908 | d12 | air |  |
| 13 | 7.575 | 1.55 | 1.61881 / 63.85 | element 7, asphere |
| 14 | -748.191 | 1 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | 7.389 | 2.21 | 1.62299 / 58.12 | element 8, asphere |
| 17 | -8.667 | 0.54 | 1.92286 / 20.88 | element 9 |
| 18 | -15.24 | d18 | air |  |
| 19 | -15.019 | 0.5 | 2.0033 / 28.27 | element 10 |
| 20 | 4.385 | 2.76 | 1.497 / 81.54 | element 11 |
| 21 | 23.375 | 0.95 | air |  |
| 22 | 16.401 | 1.86 | 1.84666 / 23.78 | element 12 |
| 23 | -170.129 | 2.97 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -6.55943E-05 | -8.82117E-07 | 7.92269E-09 | -8.91766E-11 |
| 6 | 0 | -1.11159E-04 | 3.27232E-09 | 0 | 0 |
| 7 | 0 | -3.42615E-05 | -7.16361E-07 | 9.1725E-09 | -6.93053E-11 |
| 13 | 0 | -2.18121E-04 | -5.57157E-05 | 8.11255E-06 | -3.75677E-07 |
| 14 | 0 | 4.45866E-07 | -5.4727E-05 | 9.16207E-06 | -4.54345E-07 |
| 16 | 0 | -4.68757E-04 | -3.89983E-05 | 6.28092E-06 | -3.862E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.49 | mm | 0.018 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.455 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.8 | mm | 0.0712 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
