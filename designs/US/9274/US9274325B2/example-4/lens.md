# Zoom lens, 17 elements, 56.14 to 245 mm, f/4.5 to 6.45

- lens: US9274325B2/example-4
- source: US9274325B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56.14 to 245
- f_number: 4.5 to 6.45
- half_field_deg: 13.67 to 3.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup device provided
with the same". It has 17 elements and 3 aspheric surfaces. The focal length is 56.14 to 245 mm at
f/4.5 to 6.45, with a half field of 13.67 to 3.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 56.14 | 4.5 | 13.67 | 1.1 | 16.56 | 3.07 | 19 |
| 2 | 134.3 | 5.09 | 5.81 | 41.69 | 5.97 | 5.48 | 24.71 |
| 3 | 245 | 6.45 | 3.19 | 54.52 | 0.8 | 2.1 | 47.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.233 | 2.87 | 1.497 / 81.5 | element 1 |
| 2 | 167.242 | 0.2 | air |  |
| 3 | 78.044 | 1.5 | 1.83481 / 42.7 | element 2 |
| 4 | 43.207 | 6.2 | 1.497 / 81.5 | element 3 |
| 5 | -354.013 | d5 | air |  |
| 6 | -239.68 | 0.9 | 1.804 / 46.6 | element 4 |
| 7 | 20.369 | 2.7 | 1.92286 / 18.9 | element 5 |
| 8 | 40.942 | 2.35 | air |  |
| 9 | -30.294 | 0.9 | 1.883 / 40.8 | element 6 |
| 10 | -153.408 | d10 | air |  |
| 11 | 25.748 | 2.95 | 1.73077 / 40.5 | element 7, asphere |
| 12 | -1099.756 | 6.8 | air |  |
| 13 | 16.687 | 5 | 1.497 / 81.5 | element 8 |
| 14 | -41.672 | 0.9 | 1.84666 / 23.9 | element 9 |
| 15 | 34.913 | 2.9 | air |  |
| 16 | infinity | 3.1 | air | stop |
| 17 | 66.324 | 1.75 | 1.58313 / 59.4 | element 10, asphere |
| 18 | -96.587 | 3.5 | air | asphere |
| 19 | -61.262 | 1.8 | 1.8061 / 33.3 | element 11 |
| 20 | -18.771 | 0.6 | 1.6935 / 53.2 | element 12 |
| 21 | 34.899 | 5.38 | air |  |
| 22 | 25.498 | 2.63 | 1.48749 / 70.2 | element 13 |
| 23 | -25.661 | d23 | air |  |
| 24 | 274.578 | 0.6 | 1.59522 / 67.7 | element 14 |
| 25 | 16.885 | 1.14 | 1.8 / 29.8 | element 15 |
| 26 | 19.063 | 16.04 | air |  |
| 27 | -37.712 | 2.91 | 1.70154 / 41.2 | element 16 |
| 28 | -14.184 | 1 | 1.59522 / 67.7 | element 17 |
| 29 | -64.449 | d29 | air |  |
| 30 | infinity | 1.7 | 1.544 / 60 |  |
| 31 | infinity | 1.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | 1.67355E-06 | 5.18302E-09 | -5.81024E-12 | 0 | 0 |
| 17 | 0 | -7.70609E-05 | 3.71235E-07 | 6.24668E-09 | 3.25717E-11 | -3.839E-13 |
| 18 | 0 | 9.54832E-07 | 5.46359E-07 | 7.60292E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56.14 | mm | 0.225 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 22.04 | mm | 0.0882 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.67 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 134.3 | mm | 0.537 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 27.75 | mm | 0.111 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.81 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 245 | mm | 0.98 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 50.36 | mm | 0.201 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.19 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_2` (calculated 13.9798), `ih_3` (calculated 13.9433): the printed height
  is that without distortion.
