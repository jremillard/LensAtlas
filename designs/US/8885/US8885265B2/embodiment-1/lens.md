# Zoom lens, 6 elements, 5.212 to 19.242 mm, f/3.1 to 6.77

- lens: US8885265B2/embodiment-1
- source: US8885265B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.212 to 19.242
- f_number: 3.1 to 6.77
- half_field_deg: 37.36 to 11.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 6 aspheric surfaces. The focal length is 5.212 to 19.242 mm at f/3.1 to 6.77,
with a half field of 37.36 to 11.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2121 | 3.10079 | 37.3626 | 11.2628 | 3.7133 | 3.524 | 0.447316 |
| 2 | 10.0233 | 4.40642 | 21.5327 | 4.4076 | 9.1502 | 2.907 | 0.448255 |
| 3 | 19.2423 | 6.7652 | 11.4907 | 0.5 | 17.9895 | 3.0106 | 0.458789 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.8644 | 0.3 | 1.62041 / 60.3 | element 1 |
| 2 | 4.9846 | 1.7177 | air |  |
| 3 | 10.9505 | 1.4029 | 1.6069 / 27 | element 2, asphere |
| 4 | 37.7596 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 5.1576 | 1.6884 | 1.497 / 81.6 | element 3 |
| 7 | -20.6787 | 0.2 | air |  |
| 8 | 3.7722 | 1.0522 | 1.52996 / 55.8 | element 4, asphere |
| 9 | 7.1642 | 0.6 | 1.6069 / 27 | element 5 |
| 10 | 2.7628 | d10 | air | asphere |
| 11 | 130.6604 | 1.5786 | 1.52996 / 55.8 | element 6, asphere |
| 12 | -11.2098 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.08832E-04 | -2.04287E-05 | 9.45315E-07 | 2.92829E-08 | 1.80889E-09 |
| 4 | 0 | -3.86726E-04 | -4.66391E-05 | 2.73304E-06 | -4.91257E-08 | 1.43241E-09 |
| 8 | 0 | -9.68901E-04 | -2.58799E-04 | 5.07983E-06 | -9.85068E-07 | -6.21132E-07 |
| 10 | 0 | 7.08354E-04 | -4.50523E-04 | 4.09177E-05 | -2.95424E-05 | -9.80954E-13 |
| 11 | 0 | -2.0589E-04 | -2.26415E-05 | 1.22697E-05 | -9.09644E-07 | 2.05933E-08 |
| 12 | 0 | 5.47111E-04 | -1.60423E-04 | 2.59961E-05 | -1.52383E-06 | 3.06319E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2121 | mm | 0.0208 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4474 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.3626 deg, position 1 | 3.485 | mm | 0.0697 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.0233 | mm | 0.0401 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4484 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 19.2423 | mm | 0.077 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.45913 | mm | 0.00962 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
