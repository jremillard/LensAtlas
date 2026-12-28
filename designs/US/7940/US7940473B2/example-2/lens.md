# Zoom lens, 12 elements, 5.18 to 81.78 mm, f/1.65 to 3.31

- lens: US7940473B2/example-2
- source: US7940473B2
- example: Numerical Example 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 81.78
- f_number: 1.65 to 3.31
- half_field_deg: 30.1 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 5.18 to 81.78
mm at f/1.65 to 3.31, with a half field of 30.1 to 2.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.18 | 1.65 | 30.1 | 0.6 | 27.118 | 5.486 | 8.782 | 0.717672 |
| 2 | 26.36 | 2.87 | 6.49 | 19.646 | 8.072 | 1.473 | 12.796 | 0.716002 |
| 3 | 81.78 | 3.31 | 2.1 | 26.338 | 1.38 | 10.033 | 4.235 | 0.707235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.067 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 30.297 | 6.002 | 1.60311 / 60.6 | element 2 |
| 3 | -215.921 | 0.2 | air |  |
| 4 | 25.275 | 3.311 | 1.713 / 53.9 | element 3 |
| 5 | 59.018 | d5 | air |  |
| 6 | 73.408 | 0.75 | 1.883 / 40.8 | element 4 |
| 7 | 7.171 | 1.938 | air |  |
| 8 | 23.003 | 0.7 | 1.84666 / 23.8 | element 5 |
| 9 | 13.279 | 1.926 | air |  |
| 10 | -24.043 | 0.65 | 1.7725 / 49.6 | element 6 |
| 11 | 37.971 | 0.108 | air |  |
| 12 | 16.471 | 1.805 | 1.92286 / 18.9 | element 7 |
| 13 | -181.572 | d13 | air |  |
| 14 | infinity | 2.05 | air | stop |
| 15 | 10.833 | 2.771 | 1.6935 / 53.2 | element 8, asphere |
| 16 | 34.423 | 4.665 | air |  |
| 17 | 124.516 | 0.6 | 1.84666 / 23.8 | element 9 |
| 18 | 16.229 | 0.406 | air |  |
| 19 | 17.535 | 1.511 | 1.58313 / 59.4 | element 10, asphere |
| 20 | -121.944 | d20 | air |  |
| 21 | 17.004 | 3.154 | 1.63854 / 55.4 | element 11 |
| 22 | -14.321 | 0.6 | 1.84666 / 23.8 | element 12 |
| 23 | -33.896 | d23 | air |  |
| 24 | infinity | 0.31 | 1.544 / 60 |  |
| 25 | infinity | 1 | 1.514 / 70 |  |
| 26 | infinity | 0.26 | 1.544 / 60 |  |
| 27 | infinity | 0.31 | 1.544 / 60 |  |
| 28 | infinity | 1.154 | air |  |
| 29 | infinity | 0.5 | 1.49 / 70 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.854 | 6.18E-05 | 2.66E-07 | 1.06E-09 | 4.55E-11 |
| 19 | -1.37 | -1.56E-04 | -6.64E-07 | -2.44E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.22 | mm | 0.0489 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.1 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 26.36 | mm | 0.105 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 16.23 | mm | 0.0649 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.49 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 81.78 | mm | 0.327 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.67 | mm | 0.0409 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.1 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.86515): the printed height is that without distortion.
