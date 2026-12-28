# Zoom lens, 13 elements, 12.35 to 49.4 mm, f/1.75 to 4.3

- lens: US11061203B2/example-5
- source: US11061203B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.35 to 49.4
- f_number: 1.75 to 4.3
- half_field_deg: 41.04 to 12.28
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, and image pickup apparatus and
image pickup system including the zoom lens". It has 13 elements and 2 aspheric surfaces. The focal
length is 12.35 to 49.4 mm at f/1.75 to 4.3, with a half field of 41.04 to 12.28 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d18 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.35 | 1.75 | 41.04 | 47.29 | 1.32 | 3.04 | 7.96 | 4.35 |
| 2 | 25.22 | 2.8 | 23.08 | 24.7 | 11.75 | 22.55 | 2.45 | 2.5 |
| 3 | 49.4 | 4.3 | 12.28 | 2.12 | 37.68 | 17.99 | 3.65 | 2.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.811 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 20.099 | 11.89 | air |  |
| 3 | -62.666 | 1.5 | 1.48749 / 70.2 | element 2 |
| 4 | 77.366 | 1.74 | air |  |
| 5 | 54.454 | 2.91 | 1.89286 / 20.4 | element 3 |
| 6 | 205.299 | d6 | air |  |
| 7 | infinity | 0.7 | air | stop |
| 8 | 43.896 | 6.53 | 1.58313 / 59.4 | element 4, asphere |
| 9 | -69.739 | 4 | air | asphere |
| 10 | 26.4 | 4.7 | 1.497 / 81.5 | element 5 |
| 11 | -94.06 | 1.56 | air |  |
| 12 | 228.921 | 0.9 | 1.90366 / 31.3 | element 6 |
| 13 | 22.739 | 1.76 | air |  |
| 14 | 54.004 | 3.13 | 1.497 / 81.5 | element 7 |
| 15 | -36.481 | d15 | air |  |
| 16 | -26.173 | 0.8 | 1.497 / 81.5 | element 8 |
| 17 | 165.823 | 2.45 | 1.68893 / 31.1 | element 9 |
| 18 | -167.6 | d18 | air |  |
| 19 | 38.603 | 5.05 | 1.83481 / 42.7 | element 10 |
| 20 | -809.243 | 1.2 | 1.68893 / 31.1 | element 11 |
| 21 | 22.712 | 0.63 | air |  |
| 22 | 23.639 | 6.3 | 1.497 / 81.5 | element 12 |
| 23 | -28.529 | d23 | air |  |
| 24 | -22.779 | 1 | 1.497 / 81.5 | element 13 |
| 25 | -617.158 | d25 | air |  |
| 26 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 27 | infinity | 4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.37943E-05 | 1.52797E-08 | -3.30276E-10 | 1.07445E-12 | -3.19201E-15 |
| 9 | 0 | -5.46849E-06 | 8.5755E-09 | -1.9276E-10 | 2.46482E-13 | -9.05382E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.35 | mm | 0.0494 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.14 | mm | 0.0366 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.04 deg, position 1 | 10.75 | mm | 0.215 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 25.22 | mm | 0.101 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 7.29 | mm | 0.0292 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.08 deg, position 2 | 10.75 | mm | 0.215 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 49.4 | mm | 0.198 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.28 deg, position 3 | 10.75 | mm | 0.215 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 8.4683), `ih_2` (calculated 10.2689): the printed height is
  that without distortion.
