# Zoom lens, 17 elements, 12.4 to 19.88 mm, f/4.1

- lens: US9500842B2/example-1
- source: US9500842B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 12.4 to 19.88
- f_number: 4.1
- half_field_deg: 60.18 to 47.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 3 aspheric surfaces. The focal length is 12.4 to 19.88
mm at f/4.1, with a half field of 60.18 to 47.42 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d13 | d20 | d27 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4 | 4.1 | 60.18 | 26.7 | 4.02 | 1 | 4.59 | 38.8 |
| 2 | 17.15 | 4.1 | 51.59 | 11.08 | 2.15 | 2.87 | 2.29 | 45.68 |
| 3 | 23.6 | 4.1 | 42.51 | 0.5 | 0.5 | 4.52 | 0.5 | 55.61 |
| 4 | 14.89 | 4.1 | 55.46 | 16.71 | 3.33 | 1.69 | 3.08 | 42.6 |
| 5 | 19.88 | 4.1 | 47.42 | 5.68 | 1.42 | 3.6 | 1.31 | 49.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.185 | 3.1 | 2.001 / 29.1 | element 1 |
| 2 | 25.262 | 9.54 | air |  |
| 3 | 36.27 | 2.5 | 1.883 / 40.8 | element 2, asphere |
| 4 | 22.105 | 6.42 | air |  |
| 5 | 29.521 | 2.3 | 1.55332 / 71.7 | element 3 |
| 6 | 17.529 | 7.46 | air | asphere |
| 7 | 72.683 | 1.62 | 1.91082 / 35.3 | element 4 |
| 8 | 33.654 | 7.42 | air |  |
| 9 | -52.842 | 1.6 | 1.497 / 81.5 | element 5 |
| 10 | 68.106 | 2.02 | air |  |
| 11 | 46.7 | 5.8 | 1.72047 / 34.7 | element 6 |
| 12 | -94.149 | d12 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 27.216 | 1.2 | 1.88202 / 37.2 | element 7 |
| 15 | 14.509 | 3.53 | 1.62004 / 36.3 | element 8 |
| 16 | -509.663 | 1 | air |  |
| 17 | -29.731 | 3.38 | 1.92286 / 18.9 | element 9 |
| 18 | -31.669 | 3.74 | air |  |
| 19 | 68.147 | 1.93 | 1.43875 / 94.9 | element 10 |
| 20 | -83.666 | d20 | air |  |
| 21 | infinity | 5.3 | air | stop |
| 22 | -58.487 | 1.25 | 2.00272 / 19.3 | element 11 |
| 23 | 2078.095 | 0.54 | air |  |
| 24 | -71.463 | 1 | 1.7725 / 49.6 | element 12 |
| 25 | 30.889 | 2.24 | 1.80809 / 22.8 | element 13 |
| 26 | -122.485 | 1 | air |  |
| 27 | infinity | d27 | air |  |
| 28 | 18.59 | 4.59 | 1.497 / 81.5 | element 14 |
| 29 | -31.917 | 0.1 | air |  |
| 30 | -800.695 | 1 | 2.0033 / 28.3 | element 15 |
| 31 | 24.033 | 0 | air |  |
| 32 | 24.033 | 5.37 | 1.43875 / 94.9 | element 16 |
| 33 | -48.503 | 0 | air |  |
| 34 | -48.503 | 1.4 | 1.85135 / 40.1 | element 17 |
| 35 | -54.144 | d35 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.61533E-06 | -8.52847E-09 | 1.71522E-11 | -1.87989E-14 | 1.4282E-17 |
| 6 | -0.941745 | 2.13551E-05 | -5.61566E-08 | 4.23721E-11 | -2.55585E-13 | 1.76981E-16 |
| 35 | -16.5308 | 1.81854E-05 | 1.25373E-07 | 5.64157E-10 | -1.78189E-12 | 1.99683E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.8 | mm | 0.155 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 60.18 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.15 | mm | 0.0686 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.68 | mm | 0.183 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 51.59 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 23.6 | mm | 0.0944 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.61 | mm | 0.222 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 42.51 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 14.89 | mm | 0.0596 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 42.6 | mm | 0.17 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 55.46 deg, position 4 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 19.88 | mm | 0.0795 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 49.84 | mm | 0.199 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 47.42 deg, position 5 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
