# Zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.56 to 5.66

- lens: US9939621B2/example-6
- source: US9939621B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 3.56 to 5.66
- half_field_deg: 38.5 to 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing the zoom lens". It has 10 elements and 7 aspheric surfaces. The focal length is 10.3
to 29.1 mm at f/3.56 to 5.66, with a half field of 38.5 to 15.7 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given for every position. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 8.19.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.56 | 38.5 | 19.196 | 1.6 | 4.618 | 13.255682 |
| 2 | 20.16 | not given | not given | 6.353 | 6.308 | 8.326 | 13.216922 |
| 3 | 29.1 | 5.66 | 15.7 | 2.334 | 9.827 | 12.191 | 13.182409 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.595 | 0.8 | 1.603 / 65.44 | element 1 |
| 2 | 9.305 | 3.897 | air |  |
| 3 | 105 | 1 | 1.623 / 58.163 | element 2, asphere |
| 4 | 14.94 | 0.1 | air | asphere |
| 5 | 12.251 | 2.3 | 2.001 / 25.455 | element 3 |
| 6 | 17.488 | d6 | air |  |
| 7 | 17.546 | 2.764 | 1.623 / 58.163 | element 4, asphere |
| 8 | -11.264 | 0.8 | 1.603 / 38.028 | element 5 |
| 9 | -98.822 | 1.5 | air |  |
| 10 | infinity | 1.387 | air | stop |
| 11 | 19.92 | 0.8 | 1.583 / 46.422 | element 6 |
| 12 | 7.418 | 2.957 | 1.498 / 82.57 | element 7 |
| 13 | -30.797 | 0.418 | air |  |
| 14 | 69.148 | 1.2 | 1.498 / 82.57 | element 8 |
| 15 | -235.478 | d15 | air |  |
| 16 | 84.505 | 0.8 | 1.623 / 58.163 | element 9, asphere |
| 17 | 11.2 | d17 | air | asphere |
| 18 | -48.331 | 2.762 | 1.583 / 59.46 | element 10, asphere |
| 19 | -13.37 | d19 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.989E-04 | 4.989E-06 | -2.793E-08 | 0 |
| 4 | 0 | -2.392E-04 | 5.104E-06 | -1.433E-08 | -2.533E-10 |
| 7 | 0 | -6.515E-05 | -2.091E-07 | -5.039E-09 | 5.126E-10 |
| 16 | 0 | 2.128E-04 | 3.675E-06 | -3.902E-07 | 6.158E-09 |
| 17 | 0 | 3.722E-04 | 1.473E-06 | -2.115E-07 | 0 |
| 18 | 0 | 2.156E-05 | 2.295E-06 | -5.042E-08 | 2.351E-10 |
| 19 | 0 | 5.297E-05 | 1.731E-06 | -3.031E-08 | 5.877E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.3 | mm | 0.0532 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 20.16 | mm | 0.0806 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.297 | mm | 0.0532 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.299 | mm | 0.0532 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.7 deg, position 3 | 8.19 | mm | 0.164 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 8.19 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `ih_1` (calculated 7.71901), `ih_3` (calculated 8.51647): the printed height
  is that without distortion.
- **Doubtful values** `bf_2` (calculated 13.2169), `bf_3` (calculated 13.1824): printed BF is
  nominal; paraxial focus of the printed (3-decimal index) data differs slightly at this position.
- Field: the patent prints this height for every position.
