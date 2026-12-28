# Zoom lens, 7 elements, 8.08 to 23.26 mm, f/2.87 to 5.61

- lens: US7656590B2/example-6
- source: US7656590B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 8.08 to 23.26
- f_number: 2.87 to 5.61
- half_field_deg: 30.68 to 10.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus". It has 7
elements and 6 aspheric surfaces. The focal length is 8.08 to 23.26 mm at f/2.87 to 5.61, with a
half field of 30.68 to 10.89 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 8.08 | 2.87 | 30.685 | 14 | 1.15 | 2.51 | 4.48 |
| 2 | 10.34 | 3.32 | 23.91 | 10.62 | 4.22 | 2.2 | 3.74 |
| 3 | 13.41 | 3.9 | 18.49 | 7.52 | 6.96 | 2.46 | 3.12 |
| 4 | 17.93 | 4.7 | 13.97 | 4.61 | 10.08 | 2.98 | 2.57 |
| 5 | 23.26 | 5.61 | 10.895 | 2.5 | 12.89 | 3.95 | 2.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.739 | 0.8 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 13.645 | 0.67 | 1.63494 / 23.22 | element 2 |
| 3 | 19.343 | d3 | air | asphere |
| 4 | infinity | 0 | air | stop |
| 5 | 5.01 | 1.44 | 1.83481 / 42.71 | element 3, asphere |
| 6 | -69.498 | 0.15 | air | asphere |
| 7 | 11.772 | 1.1 | 1.83481 / 42.71 | element 4 |
| 8 | -614.613 | 0.5 | 1.80518 / 25.42 | element 5 |
| 9 | 3.408 | d9 | air |  |
| 10 | 212.094 | 0.8 | 1.52542 / 55.78 | element 6 |
| 11 | 24.454 | d11 | air | asphere |
| 12 | 103.939 | 2.11 | 1.7432 / 49.34 | element 7 |
| 13 | -10.38 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 8.816 | -4.13122E-04 | 2.62067E-05 | -5.70488E-07 | 4.91698E-09 |
| 3 | 9.676 | -7.27584E-04 | 2.58033E-05 | -5.21907E-07 | -1.06649E-09 |
| 5 | -1.245 | 7.19784E-04 | -1.53107E-05 | 3.19896E-06 | 0 |
| 6 | 0 | 5.311E-04 | -2.86233E-05 | 3.81056E-06 | 0 |
| 11 | 0 | 1.07531E-04 | -9.60733E-07 | -7.21707E-07 | 1.57456E-08 |
| 13 | -0.56 | 2.26496E-04 | -1.07789E-05 | 4.12967E-07 | -3.58833E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.08 | mm | 0.0323 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.685 deg, position 1 | 4.55 | mm | 0.091 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.13 | mm | 0.0245 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 10.34 | mm | 0.0414 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.91 deg, position 2 | 4.55 | mm | 0.091 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.39 | mm | 0.0216 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 13.41 | mm | 0.0536 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 18.49 deg, position 3 | 4.55 | mm | 0.091 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.77 | mm | 0.0191 | printed | TABLE-US-00006 or the text next to it |
| f_4 | focal length | position 4 | 17.93 | mm | 0.0717 | printed | TABLE-US-00006 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 13.97 deg, position 4 | 4.55 | mm | 0.091 | printed | TABLE-US-00006 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.22 | mm | 0.0169 | printed | TABLE-US-00006 or the text next to it |
| f_5 | focal length | position 5 | 23.26 | mm | 0.093 | printed | TABLE-US-00006 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 10.895 deg, position 5 | 4.55 | mm | 0.091 | printed | TABLE-US-00006 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 3.85 | mm | 0.0154 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
