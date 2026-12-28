# Zoom lens, 8 elements, 6.797 to 44.45 mm, f/3.38 to 6.26

- lens: US8462443B2/embodiment-1
- source: US8462443B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.797 to 44.45
- f_number: 3.38 to 6.26
- half_field_deg: 30.87 to 4.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.797 to 44.45 mm at f/3.38 to 6.26,
with a half field of 30.87 to 4.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.7966 | 3.37524 | 30.8736 | 0.6 | 17.2604 | 2.4311 | 7.1669 | 0.497643 |
| 2 | 14.4264 | 3.90094 | 14.946 | 8.603 | 7.1565 | 3.7617 | 8.8889 | 0.511974 |
| 3 | 44.45 | 6.26203 | 4.8778 | 17.7617 | 1.3 | 20.611 | 2.9987 | 0.495864 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.27352 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 16.49277 | 3.2 | 1.72916 / 54.7 | element 2 |
| 3 | 117.7034 | d3 | air |  |
| 4 | -551.7828 | 1.2 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.89716 | 1.94 | air | asphere |
| 6 | 8.72337 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 14.57504 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.53459 | 2.5 | 1.77377 / 47.2 | element 5, asphere |
| 10 | 15.97304 | 0.4 | 1.80518 / 25.5 | element 6 |
| 11 | 3.86773 | 0.5 | air |  |
| 12 | 11.87353 | 1.8 | 1.72916 / 54.7 | element 7 |
| 13 | -75.00131 | d13 | air |  |
| 14 | 14.48408 | 1.8 | 1.58913 / 61.3 | element 8, asphere |
| 15 | -104.9085 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 6.35805E-06 | 3.23164E-07 | 0 | 0 |
| 5 | -2.54216 | 1.28993E-03 | -1.6196E-05 | 3.66074E-07 | -1.38864E-09 |
| 9 | -0.378055 | 5.10493E-05 | 1.60037E-05 | -2.91615E-06 | 2.64245E-07 |
| 14 | 0 | 2.8441E-05 | 1.40555E-06 | -3.29006E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7966 | mm | 0.0272 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49778 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.8736 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 14.4264 | mm | 0.0577 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51223 | mm | 0.00721 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.946 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 44.45 | mm | 0.178 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.49656 | mm | 0.0222 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.8778 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
