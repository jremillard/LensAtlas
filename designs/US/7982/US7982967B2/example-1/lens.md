# Zoom lens, 12 elements, 4.39 to 26.88 mm, f/2.87 to 4.07

- lens: US7982967B2/example-1
- source: US7982967B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.39 to 26.88
- f_number: 2.87 to 4.07
- half_field_deg: 38.44 to 8.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 4.39 to 26.88
mm at f/2.87 to 4.07, with a half field of 38.44 to 8.2 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d21 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.39 | 2.87 | 38.44 | 0.7 | 39.65 | 6.3 | 4.73 | 3.02 | 5.03 | 0.998155 |
| 2 | 11.06 | 3.61 | 19.31 | 15.91 | 18.17 | 1.98 | 2.75 | 3.08 | 13.33 | 1.009842 |
| 3 | 125.86 | 5.41 | 1.76 | 60.24 | 1.49 | 1.48 | 9.75 | 14.55 | 7.53 | 1.019535 |
| 4 | 5.4 | 3.05 | 35.67 | 2.51 | 32.95 | 4.35 | 4.2 | 2.99 | 6.91 | 1.011418 |
| 5 | 26.88 | 4.07 | 8.2 | 37.96 | 7.2 | 4.01 | 1.69 | 3.88 | 19.4 | 1.007744 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.113 | 1.7 | 1.8061 / 33.3 | element 1 |
| 2 | 48.704 | 5.3 | 1.497 / 81.5 | element 2 |
| 3 | -623.945 | 0.2 | air |  |
| 4 | 49.828 | 4 | 1.60311 / 60.6 | element 3 |
| 5 | 292.398 | d5 | air |  |
| 6 | 93.597 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 9.6 | 2.6 | air |  |
| 8 | 22.25 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 12.772 | 3.1 | air |  |
| 10 | -36.479 | 0.7 | 1.883 / 40.8 | element 6 |
| 11 | 141.244 | 0.2 | air |  |
| 12 | 20.042 | 2 | 1.94595 / 18 | element 7 |
| 13 | 141.44 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 9.709 | 3 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -64.624 | 3 | air | asphere |
| 17 | 26.584 | 0.7 | 1.84666 / 23.9 | element 9 |
| 18 | 9.029 | 0.6 | air |  |
| 19 | 21.635 | 2 | 1.48749 / 70.2 | element 10 |
| 20 | -17.535 | 0.3 | air |  |
| 21 | infinity | d21 | air |  |
| 22 | -34.124 | 1 | 1.48749 / 70.2 | element 11 |
| 23 | 40.936 | d23 | air |  |
| 24 | 18.546 | 2 | 1.48749 / 70.2 | element 12 |
| 25 | -94.734 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | -1.46351 | 7.64334E-05 | -4.11645E-08 | 5.81605E-10 |
| 16 | 35.9481 | 4.87863E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.0176 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.69 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.44 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.06 | mm | 0.0442 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.99 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.31 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 125.86 | mm | 0.503 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.19 | mm | 0.0629 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.76 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 5.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 8.57 | mm | 0.0343 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 35.67 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 26.88 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 21.06 | mm | 0.0842 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 8.2 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.08316), `ih_4` (calculated 3.55841): the printed height
  is that without distortion.
