# Zoom lens, 14 elements, 6.18 to 182.67 mm, f/2.06 to 4.64

- lens: US11314065B2/example-2
- source: US11314065B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 182.67
- f_number: 2.06 to 4.64
- half_field_deg: 36.1 to 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
14 elements and 2 aspheric surfaces. The focal length is 6.18 to 182.67 mm at f/2.06 to 4.64, with a
half field of 36.1 to 1.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d15 | d19 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 2.06 | 36.1 | 1.14 | 49.71 | 17.35 | 7.42 | 3.07 | 14.15 |
| 2 | 40.49 | 3.86 | 6.4 | 34.89 | 15.97 | 1.49 | 4.35 | 12.52 | 23.63 |
| 3 | 182.67 | 4.64 | 1.4 | 49.35 | 1.5 | 1.5 | 1.98 | 32.42 | 6.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.275 | 1.53 | 1.8919 / 37.1 | element 1 |
| 2 | 49.992 | 5.53 | 1.497 / 81.5 | element 2 |
| 3 | -14027.8 | 0.17 | air |  |
| 4 | 53.558 | 3.62 | 1.497 / 81.5 | element 3 |
| 5 | 211.028 | 0.17 | air |  |
| 6 | 59.823 | 3.51 | 1.497 / 81.5 | element 4 |
| 7 | 407.517 | d7 | air |  |
| 8 | -456.451 | 0.83 | 1.83481 / 42.7 | element 5 |
| 9 | 12.92 | 6.06 | air |  |
| 10 | -26.535 | 2.11 | 1.963 / 24.1 | element 6 |
| 11 | -16.317 | 0.71 | 1.804 / 46.5 | element 7 |
| 12 | 81.362 | 0.17 | air |  |
| 13 | 31.966 | 2.26 | 1.963 / 24.1 | element 8 |
| 14 | 418.296 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 11.038 | 4.59 | 1.55332 / 71.7 | element 9, asphere |
| 17 | -112.788 | 2.55 | air | asphere |
| 18 | 27.415 | 1.17 | 1.8919 / 37.1 | element 10 |
| 19 | 9.856 | d19 | air |  |
| 20 | 25.742 | 1.33 | 1.48749 / 70.2 | element 11 |
| 21 | 349.321 | d21 | air |  |
| 22 | 21.615 | 1.96 | 1.6968 / 55.5 | element 12 |
| 23 | -129.475 | 0.61 | air |  |
| 24 | -27.326 | 0.6 | 1.60342 / 38 | element 13 |
| 25 | 18.051 | 1.49 | air |  |
| 26 | 20.275 | 3.38 | 1.48749 / 70.2 | element 14 |
| 27 | -21.505 | d27 | air |  |
| 28 | infinity | 0.92 | 1.51633 / 64.1 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 16 | -0.516072 | -9.09293E-06 |
| 17 | 0 | 1.27349E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 15.76 | mm | 0.063 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.1 deg, position 1 | 3.93 | mm | 0.0786 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 40.49 | mm | 0.162 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 25.23 | mm | 0.101 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 182.67 | mm | 0.731 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.71 | mm | 0.0913 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
