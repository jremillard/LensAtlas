# Zoom lens, 10 elements, 4.1 to 19.6 mm, f/2.48 to 5.75

- lens: US9429767B2/table-6
- source: US9429767B2
- example: Table 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 19.6
- f_number: 2.48 to 5.75
- half_field_deg: 37.28 to 8.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Imaging optical system". It has 10 elements and 10
aspheric surfaces. The focal length is 4.1 to 19.6 mm at f/2.48 to 5.75, with a half field of 37.28
to 8.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d20 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 2.48 | 37.28 | 13.701 | 1.717 | 1.5 | 0.372133 |
| 2 | 8.96 | 3.96 | 19.03 | 6.683 | 2.027 | 8.208 | 0.374539 |
| 3 | 19.6 | 5.75 | 8.89 | 0.245 | 11.897 | 4.777 | 0.375364 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1000 | 0.4 | 1.55332 / 71.7 | element 1, asphere |
| 2 | 5.137 | 1.9 | air | asphere |
| 3 | infinity | 4 | 2.001 / 29.1 |  |
| 4 | infinity | 0.104 | air |  |
| 5 | -1000 | 1.061 | 1.94594 / 18 | element 2 |
| 6 | -15.488 | 0.239 | air |  |
| 7 | -9.704 | 0.6 | 1.88202 / 37.2 | element 3, asphere |
| 8 | -80.929 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 5.213 | 1.801 | 1.55332 / 71.7 | element 4, asphere |
| 11 | -14.818 | 0.107 | air | asphere |
| 12 | 10.73 | 1.387 | 1.497 / 81.6 | element 5 |
| 13 | -60.78 | 0.539 | 1.91082 / 35.3 | element 6 |
| 14 | 5.019 | 0.688 | air |  |
| 15 | 8.705 | 1.436 | 1.59349 / 67 | element 7 |
| 16 | -11.555 | d16 | air |  |
| 17 | -14.117 | 0.644 | 1.92286 / 20.9 | element 8 |
| 18 | -8.663 | 0.662 | air |  |
| 19 | -10.626 | 0.5 | 1.80139 / 45.5 | element 9, asphere |
| 20 | 18.283 | d20 | air | asphere |
| 21 | 438.675 | 1.263 | 1.54358 / 55.7 | element 10, asphere |
| 22 | -11.447 | 0.87 | air | asphere |
| 23 | infinity | 4.6 | 1.7725 / 49.6 |  |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.03276E-04 | 3.39688E-05 | -1.33401E-07 | -7.65268E-09 |
| 2 | -0.0817 | -9.89902E-04 | 1.35186E-05 | -1.53576E-08 | 1.26747E-07 |
| 7 | 0 | 2.97886E-04 | -2.58625E-05 | 7.28337E-07 | 1.01046E-07 |
| 8 | 0 | 5.64449E-05 | -3.58157E-05 | 2.73423E-06 | -5.07294E-08 |
| 10 | -3.3293 | 2.21688E-03 | -8.40086E-05 | 4.02543E-06 | -1.18588E-07 |
| 11 | 0 | 6.61966E-04 | -1.65326E-05 | 1.1426E-06 | -6.45036E-08 |
| 19 | 0 | -3.23608E-04 | -8.26526E-05 | 2.21271E-05 | -1.04279E-06 |
| 20 | 0 | -9.14464E-05 | -5.08511E-05 | 1.59273E-05 | -4.98904E-07 |
| 21 | 0 | 1.55851E-03 | -4.71717E-04 | 2.52328E-05 | -1.36327E-06 |
| 22 | 0 | 2.08769E-03 | -4.80051E-04 | 2.06136E-05 | -7.82542E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.28 deg, position 1 | 2.53 | mm | 0.0506 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 8.96 | mm | 0.0358 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.03 deg, position 2 | 2.97 | mm | 0.0594 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.0098 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.89 deg, position 3 | 3.08 | mm | 0.0616 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
