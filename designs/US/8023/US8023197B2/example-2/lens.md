# Zoom lens, 11 elements, 6.9 to 65.89 mm, f/3.09 to 5.18

- lens: US8023197B2/example-2
- source: US8023197B2
- example: Numerical Example 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9 to 65.89
- f_number: 3.09 to 5.18
- half_field_deg: 29.3 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera with the same". It has
11 elements and 4 aspheric surfaces. The focal length is 6.9 to 65.89 mm at f/3.09 to 5.18, with a
half field of 29.3 to 3.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.9 | 3.09 | 29.3 | 0.94 | 9.73 | 15.65 | 11.29 | 7.06 | 0.154857 |
| 2 | 21.71 | 3.83 | 10.1 | 6.59 | 4.08 | 5.24 | 19.16 | 9.55 | 0.154876 |
| 3 | 65.89 | 5.18 | 3.4 | 10.48 | 0.3 | 0.5 | 30.98 | 2.48 | 0.120608 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.609 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 18.687 | 5.16 | 1.5924 / 68.3 | element 2 |
| 3 | 3414.89 | 0.05 | air |  |
| 4 | 19.84 | 3.2 | 1.7725 / 49.6 | element 3 |
| 5 | 101.248 | d5 | air |  |
| 6 | -243.064 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 7.397 | 3.42 | air |  |
| 8 | -17.791 | 0.7 | 1.7725 / 49.6 | element 5, asphere |
| 9 | 25.431 | 0.05 | air |  |
| 10 | 16.268 | 2.04 | 1.92286 / 18.9 | element 6 |
| 11 | -258.652 | d11 | air |  |
| 12 | infinity | 8.5 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 10.373 | 3.76 | 1.6935 / 53.2 | element 7, asphere |
| 16 | -86.327 | 1.74 | air | asphere |
| 17 | 50.499 | 0.7 | 1.76182 / 26.5 | element 8 |
| 18 | 9.01 | 0.52 | air |  |
| 19 | 31.821 | 1.77 | 1.61272 / 58.7 | element 9 |
| 20 | -35.124 | d20 | air |  |
| 21 | 16.819 | 2.56 | 1.6968 / 55.5 | element 10, asphere |
| 22 | -32.496 | 0.6 | 1.84666 / 23.8 | element 11 |
| 23 | -725.734 | d23 | air |  |
| 24 | infinity | 0.31 | 1.54427 / 70.6 |  |
| 25 | infinity | 0.5 | 1.494 / 75 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.49831 / 65.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.721881 | 1.01923E-05 | 1.60897E-06 | -6.61072E-08 | 1.24904E-09 |
| 15 | -0.363771 | -5.74951E-05 | -4.44172E-07 | -1.35331E-08 | 0 |
| 16 | 0 | -3.49402E-06 | -4.40871E-07 | -1.94332E-08 | 0 |
| 21 | 0.368775 | 1.59968E-05 | -1.203E-07 | 2.86299E-09 | -3.14804E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.14 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 29.3 deg, position 1 | 3.95 | mm | 0.079 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 21.71 | mm | 0.0868 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.15 | mm | 0.0109 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.1 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 65.89 | mm | 0.264 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.13 | mm | 0.0329 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.4 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_1` (calculated 0.154857): printed BF 0.14 against 0.155 from the spaces
  rounded to 0.01 mm.
- **Doubtful values** `ih_1` (calculated 3.59724), `ih_3` (calculated 3.9864): the printed height is
  that without distortion.
