# Zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56 to 5.66

- lens: US9939621B2/example-1
- source: US9939621B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 9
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
manufacturing the zoom lens". It has 9 elements and 7 aspheric surfaces. The focal length is 10.3 to
29.1 mm at f/3.56 to 5.66, with a half field of 38.5 to 15.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.56 | 38.5 | 17.948 | 1.6 | 5.138 | 13.24129 |
| 2 | 18.383 | not given | not given | 7.23 | 6.325 | 7.347 | 13.205205 |
| 3 | 29.1 | 5.66 | 15.7 | 2.253 | 11.865 | 10.568 | 13.146037 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.401 | 0.8 | 1.603 / 65.44 | element 1 |
| 2 | 8.933 | 3.247 | air |  |
| 3 | 81.43 | 1 | 1.623 / 58.163 | element 2, asphere |
| 4 | 14.381 | 0.217 | air | asphere |
| 5 | 11.61 | 2.3 | 2.001 / 25.455 | element 3 |
| 6 | 16.466 | d6 | air |  |
| 7 | 17.188 | 2.688 | 1.623 / 58.163 | element 4, asphere |
| 8 | -8.884 | 0.8 | 1.603 / 38.028 | element 5 |
| 9 | -46.602 | 1.5 | air |  |
| 10 | infinity | 2.989 | air | stop |
| 11 | 18.062 | 0.8 | 1.583 / 46.422 | element 6 |
| 12 | 6.945 | 3.024 | 1.498 / 82.57 | element 7 |
| 13 | -30.319 | d13 | air |  |
| 14 | 95.105 | 0.8 | 1.623 / 58.163 | element 8, asphere |
| 15 | 11.725 | d15 | air | asphere |
| 16 | -30.246 | 2.9 | 1.583 / 59.46 | element 9, asphere |
| 17 | -11.506 | d17 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.341E-04 | 4.946E-06 | -2.851E-08 | 0 |
| 4 | 0 | -1.733E-04 | 4.608E-06 | -2.877E-09 | -4.422E-10 |
| 7 | 0 | -6.445E-05 | -1.03E-06 | 3.176E-08 | 1.259E-11 |
| 14 | 0 | 5.106E-04 | -1.42E-05 | -1.448E-07 | 1.178E-08 |
| 15 | 0 | 7.701E-04 | -1.866E-05 | 1.925E-07 | 0 |
| 16 | 0 | 1.161E-04 | 1.252E-06 | -3.371E-08 | 1.439E-10 |
| 17 | 0 | 1.152E-04 | 1.558E-06 | -2.62E-08 | 8.016E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.299 | mm | 0.0532 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 18.383 | mm | 0.0735 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.299 | mm | 0.0532 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.299 | mm | 0.0532 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.7 deg, position 3 | 8.19 | mm | 0.164 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 8.19 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `bf_1` (calculated 13.2413), `bf_2` (calculated 13.2052), `bf_3` (calculated
  13.146): printed BF is nominal; paraxial focus of the printed (3-decimal index) data differs
  slightly at this position.
- **Doubtful values** `ih_1` (calculated 7.72262), `ih_3` (calculated 8.51467): the printed height
  is that without distortion.
- Field: the patent prints this height for every position.
