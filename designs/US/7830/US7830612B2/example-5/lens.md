# Zoom lens, 11 elements, 5.38 to 52.69 mm, f/2.88 to 4.18

- lens: US7830612B2/example-5
- source: US7830612B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.38 to 52.69
- f_number: 2.88 to 4.18
- half_field_deg: 35.6 to 4.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kanushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 3 aspheric surfaces. The focal length is 5.38 to 52.69
mm at f/2.88 to 4.18, with a half field of 35.6 to 4.18 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.38 | 2.88 | 35.6 | 0.76 | 18.5 | 1.74 | 3.72 | 3.3 |
| 2 | 19.88 | 3.84 | 10.96 | 15.08 | 3.93 | 7.1 | 5.11 | 2.16 |
| 3 | 52.69 | 4.18 | 4.18 | 27.65 | 1.09 | 5.74 | 8.54 | 1.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.599 | 1.27 | 1.84666 / 23.9 | element 1 |
| 2 | 27.041 | 3.88 | 1.48749 / 70.2 | element 2 |
| 3 | 237.616 | 0.24 | air |  |
| 4 | 30.838 | 2.85 | 1.70731 / 54.3 | element 3 |
| 5 | 121.146 | d5 | air |  |
| 6 | 62.96 | 0.97 | 1.86845 / 42.1 | element 4 |
| 7 | 6.958 | 3.29 | air |  |
| 8 | -29.264 | 0.85 | 1.81815 / 46.1 | element 5 |
| 9 | 16.475 | 0.56 | air |  |
| 10 | 13.256 | 1.96 | 1.92286 / 18.9 | element 6 |
| 11 | 73.933 | d11 | air |  |
| 12 | 14.924 | 2.85 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -19.197 | 2.39 | air | asphere |
| 14 | infinity | 2.09 | air | stop |
| 15 | 40.818 | 0.97 | 1.92271 / 18.9 | element 8 |
| 16 | 10.738 | 0.27 | air |  |
| 17 | 13.526 | 2.19 | 1.78736 / 48.5 | element 9 |
| 18 | -16.033 | d18 | air |  |
| 19 | -172.133 | 0.85 | 1.57129 / 42.4 | element 10 |
| 20 | 8.659 | d20 | air | asphere |
| 21 | 156.632 | 2.18 | 1.78084 / 49 | element 11 |
| 22 | -13.062 | d22 | air |  |
| 23 | infinity | 0.8 | 1.49 / 70 |  |
| 24 | infinity | 3.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -1.18045 | -1.07674E-04 | -9.59113E-07 | 3.58907E-09 | -1.4564E-10 |
| 13 | -8.29356 | -8.00732E-05 | 2.80192E-07 | 7.05708E-09 | -3.74408E-11 |
| 20 | 0.725552 | 1.34001E-04 | -7.43617E-06 | -1.34818E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.38 | mm | 0.0215 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.16 | mm | 0.0286 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.6 deg, position 1 | 3.85 | mm | 0.077 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 19.88 | mm | 0.0795 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.02 | mm | 0.0241 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.96 deg, position 2 | 3.85 | mm | 0.077 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 52.69 | mm | 0.211 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.88 | mm | 0.0263 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.18 deg, position 3 | 3.85 | mm | 0.077 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.67028), `ih_2` (calculated 4.01252): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 4.90797): printed BF 4.88 equals the table spaces; paraxial
  focus of the rounded data is 4.908.
