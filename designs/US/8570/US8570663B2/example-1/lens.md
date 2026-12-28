# Zoom lens, 12 elements, 4.52 to 138.07 mm, f/1.44 to 4.8

- lens: US8570663B2/example-1
- source: US8570663B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.52 to 138.07
- f_number: 1.44 to 4.8
- half_field_deg: 33.59 to 1.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the zoom lens". It has 12 elements and 3 aspheric surfaces. The focal length is 4.52 to 138.07
mm at f/1.44 to 4.8, with a half field of 33.59 to 1.24 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.52 | 1.44 | 33.59 | 0.6 | 25.37 | 11.3 | 10.48 |
| 2 | 59.42 | 4.46 | 2.89 | 22.08 | 3.89 | 6.29 | 15.49 |
| 3 | 88.05 | 4.7 | 1.95 | 23.75 | 2.22 | 12.14 | 9.64 |
| 4 | 138.07 | 4.8 | 1.24 | 24.47 | 1.5 | 19.89 | 1.89 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.688 | 1.2 | 2.001 / 29.1 | element 1 |
| 2 | 28.337 | 6.32 | 1.497 / 81.5 | element 2 |
| 3 | 261.194 | 0.15 | air |  |
| 4 | 29.732 | 4.21 | 1.497 / 81.5 | element 3 |
| 5 | 160.454 | 0.15 | air |  |
| 6 | 28.3 | 2.47 | 1.62299 / 58.2 | element 4 |
| 7 | 63.611 | d7 | air |  |
| 8 | 32.706 | 0.5 | 2.001 / 29.1 | element 5 |
| 9 | 5.453 | 3 | air |  |
| 10 | -23.309 | 0.5 | 2.001 / 29.1 | element 6 |
| 11 | 24.249 | 0.15 | air |  |
| 12 | 12.28 | 2.26 | 1.92286 / 18.9 | element 7 |
| 13 | -14.89 | 0.5 | 1.883 / 40.8 | element 8 |
| 14 | 71.077 | d14 | air |  |
| 15 | infinity | 1.4 | air | stop |
| 16 | 10.517 | 4.9 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -30.407 | 0.15 | air | asphere |
| 18 | 24.415 | 0.7 | 2.001 / 29.1 | element 10 |
| 19 | 9.792 | d19 | air |  |
| 20 | 16.627 | 3.25 | 1.55332 / 71.7 | element 11, asphere |
| 21 | -12.131 | 0.5 | 1.94595 / 18 | element 12 |
| 22 | -17.148 | d22 | air |  |
| 23 | infinity | 3 | 1.51633 / 64.1 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -0.995646 | 1.34143E-05 | 2.06063E-07 | 8.17179E-10 | -1.21846E-12 |
| 17 | -10.8223 | 6.08106E-05 | -1.26736E-07 | 0 | 0 |
| 20 | 1.39372 | -7.59345E-05 | -6.22784E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.52 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.46 | mm | 0.0538 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.59 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 59.42 | mm | 0.238 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.47 | mm | 0.0739 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 2.89 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 88.05 | mm | 0.352 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.62 | mm | 0.0505 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.95 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 138.07 | mm | 0.552 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.87 | mm | 0.069 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 1.24 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
