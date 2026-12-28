# Zoom lens, 11 elements, 3.6 to 70.2 mm, f/3.1 to 6

- lens: US8243371B2/table-17
- source: US8243371B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 70.2
- f_number: 3.1 to 6
- half_field_deg: 42.2 to 2.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "High zoom-ratio zoom lens system". It has 11
elements and 8 aspheric surfaces. The focal length is 3.6 to 70.2 mm at f/3.1 to 6, with a half
field of 42.2 to 2.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 3.1 | 42.2 | 0.42 | 12.201 | 2.5 | 2.452 | 0.505433 |
| 2 | 14.1 | 5 | 11.3 | 11.589 | 5.435 | 8.824 | 4.594 | 0.497475 |
| 3 | 70.2 | 6 | 2.3 | 23.597 | 0.946 | 13.899 | 1.8 | 0.498386 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.768 | 0.78 | 2.001 / 29.1 | element 1 |
| 2 | 19.749 | 0.513 | air |  |
| 3 | 24.301 | 1.964 | 1.435 / 95 | element 2 |
| 4 | 135.63 | 0.1 | air |  |
| 5 | 19.393 | 2.388 | 1.59282 / 68.6 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | 63.645 | 0.55 | 1.883 / 40.8 | element 4 |
| 8 | 6.2 | 1.77 | air |  |
| 9 | -17.17 | 0.55 | 1.7725 / 49.6 | element 5 |
| 10 | 6.016 | 0.1 | air |  |
| 11 | 5.372 | 1.2 | 2.00178 / 19.3 | element 6, asphere |
| 12 | 13.471 | d12 | air | asphere |
| 13 | infinity | 0.6 | air | stop |
| 14 | 4.015 | 1.344 | 1.497 / 81.6 | element 7, asphere |
| 15 | -10.324 | 0.1 | air | asphere |
| 16 | 3.309 | 1.198 | 1.48749 / 70.4 | element 8 |
| 17 | 6.278 | 0.5 | 1.90366 / 31.3 | element 9 |
| 18 | 2.358 | d18 | air |  |
| 19 | 25.857 | 2.158 | 1.54358 / 55.7 | element 10, asphere |
| 20 | -6.398 | 0.05 | air | asphere |
| 21 | -14.659 | 0.55 | 1.6355 / 23.9 | element 11, asphere |
| 22 | -409.772 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.64 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.458E-03 | -2.669E-05 | -4.796E-06 | 0 |
| 12 | 0 | -1.038E-03 | -2.952E-05 | -3.488E-06 | 0 |
| 14 | -1 | -1.769E-04 | 1.788E-04 | -2.031E-05 | 0 |
| 15 | 0 | 5.39E-04 | 1.995E-04 | -2.571E-05 | 0 |
| 19 | 0 | 5.303E-04 | 1.182E-04 | -4.444E-06 | 0 |
| 20 | 0 | 3.796E-03 | -2.177E-04 | 8.724E-06 | -2.191E-07 |
| 21 | 0 | 2.715E-03 | -2.634E-04 | 5.511E-06 | 0 |
| 22 | 0 | 1.607E-03 | -3.303E-04 | 1.924E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.2 deg, position 1 | 2.8 | mm | 0.056 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 14.1 | mm | 0.0564 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51 | mm | 0.00705 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.3 deg, position 2 | 2.8 | mm | 0.056 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 70.2 | mm | 0.281 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.51 | mm | 0.0351 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.3 deg, position 3 | 2.8 | mm | 0.056 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 0.497475): fB printed 0.51 for all positions; paraxial focus
  at the middle position is 0.497.
- **Doubtful value** `ih_3` (calculated 2.74222): the printed height is that without distortion.
