# Zoom lens, 11 elements, 5.12 to 26.13 mm, f/2.87 to 3.95

- lens: US7982967B2/example-5
- source: US7982967B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.12 to 26.13
- f_number: 2.87 to 3.95
- half_field_deg: 34.24 to 8.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.12 to 26.13
mm at f/2.87 to 3.95, with a half field of 34.24 to 8.43 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.12 | 2.87 | 34.24 | 0.7 | 33.16 | 8.25 | 2.84 | 5.87 | 7.11 | 0.988807 |
| 2 | 12.25 | 3.81 | 17.56 | 14.03 | 17.52 | 1.98 | 3.26 | 5.81 | 14.39 | 0.99641 |
| 3 | 146.99 | 5.27 | 1.51 | 59.02 | 1.48 | 1.48 | 8.38 | 16.97 | 9.58 | 0.991429 |
| 4 | 6.46 | 3.2 | 30.94 | 2.59 | 28.54 | 4.96 | 3.52 | 6.13 | 8.08 | 0.992921 |
| 5 | 26.13 | 3.95 | 8.43 | 33.79 | 7.22 | 5.22 | 1.9 | 6.7 | 20.59 | 1.001932 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.971 | 1.6 | 1.8061 / 33.3 | element 1 |
| 2 | 46.299 | 4.8 | 1.497 / 81.5 | element 2 |
| 3 | -362.872 | 0.2 | air |  |
| 4 | 47.297 | 3.7 | 1.63854 / 55.4 | element 3 |
| 5 | 315.816 | d5 | air |  |
| 6 | 82.996 | 1 | 1.883 / 40.8 | element 4 |
| 7 | 8.082 | 4.2 | air |  |
| 8 | -22.909 | 0.7 | 1.83481 / 42.7 | element 5 |
| 9 | 52.841 | 0.2 | air |  |
| 10 | 19.73 | 2 | 1.94595 / 18 | element 6 |
| 11 | 689.144 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.995 | 3 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -65.864 | 2.96 | air | asphere |
| 15 | 23.488 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 9.058 | 0.8 | air |  |
| 17 | 20.907 | 2 | 1.48749 / 70.2 | element 9 |
| 18 | -22.252 | 0.3 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | -20.003 | 1 | 1.48749 / 70.2 | element 10 |
| 21 | -126.687 | d21 | air |  |
| 22 | 22.124 | 2 | 1.48749 / 70.2 | element 11 |
| 23 | -69.297 | d23 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -1.47174 | 7.5383E-05 | 3.99057E-08 | -1.91817E-09 |
| 14 | 5.37662 | 2.13359E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.12 | mm | 0.0205 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.77 | mm | 0.0351 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.24 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 12.25 | mm | 0.049 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.05 | mm | 0.0642 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.56 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 146.99 | mm | 0.588 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 11.24 | mm | 0.0735 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.51 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 6.46 | mm | 0.0258 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 9.73 | mm | 0.0389 | printed | TABLE-US-00005 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 30.94 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 26.13 | mm | 0.105 | printed | TABLE-US-00005 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 22.25 | mm | 0.089 | printed | TABLE-US-00005 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 8.43 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.10422), `ih_4` (calculated 3.57096): the printed height
  is that without distortion.
