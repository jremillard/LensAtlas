# Zoom lens, 9 elements, 10.2 to 29.4 mm, f/3.6 to 6.4

- lens: US9939621B2/example-11
- source: US9939621B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.2 to 29.4
- f_number: 3.6 to 6.4
- half_field_deg: 38.1 to 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing the zoom lens". It has 9 elements and 7 aspheric surfaces. The focal length is 10.2 to
29.4 mm at f/3.6 to 6.4, with a half field of 38.1 to 15.2 degrees. The table gives 3 positions.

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
| 1 | 10.2 | 3.6 | 38.1 | 18.51 | 1.57 | 5.36 | 13.268895 |
| 2 | 20 | not given | not given | 6.32 | 6.56 | 8.74 | 13.360058 |
| 3 | 29.4 | 6.4 | 15.2 | 2.14 | 11.21 | 11.31 | 13.204399 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.926 | 0.8 | 1.618 / 63.3 | element 1 |
| 2 | 9.887 | 2.207 | air |  |
| 3 | 22.899 | 1 | 1.623 / 58.2 | element 2, asphere |
| 4 | 9.089 | 0.862 | air | asphere |
| 5 | 11.594 | 1.892 | 2.001 / 25.5 | element 3 |
| 6 | 17.515 | d6 | air |  |
| 7 | 15.735 | 3.218 | 1.619 / 63.9 | element 4, asphere |
| 8 | -10.904 | 0.8 | 1.603 / 38 | element 5 |
| 9 | -75.326 | 2.678 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 16.112 | 0.8 | 1.583 / 46.5 | element 6 |
| 12 | 6.544 | 2.114 | 1.498 / 82.6 | element 7 |
| 13 | -31.376 | d13 | air |  |
| 14 | 39.745 | 0.8 | 1.619 / 63.9 | element 8, asphere |
| 15 | 10.56 | d15 | air | asphere |
| 16 | -23.03 | 2.584 | 1.517 / 63.9 | element 9, asphere |
| 17 | -10.518 | d17 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.833E-04 | 9.067E-06 | -6.487E-08 | 7.866E-11 |
| 4 | 0 | -5.554E-04 | 8.416E-06 | -3.144E-08 | -7.595E-10 |
| 7 | 0 | -6.517E-05 | -1.259E-06 | 3.629E-08 | 8.838E-11 |
| 14 | 0 | 8.336E-04 | -3.542E-05 | 1.312E-07 | 3.038E-08 |
| 15 | 0 | 1.164E-03 | -4.103E-05 | 8.025E-07 | -4.76E-09 |
| 16 | 0 | 1.801E-04 | 1.181E-06 | -3.912E-08 | 1.795E-11 |
| 17 | 0 | 1.621E-04 | 1.593E-06 | -2.352E-08 | -1.206E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.2 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.3 | mm | 0.0532 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.1 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.3 | mm | 0.0532 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.3 | mm | 0.0532 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.2 deg, position 3 | 8.19 | mm | 0.164 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Image height 8.19 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih_1` (calculated 7.61755): the printed height may be that of the image
  sensor, or a rounded field angle.
- **Doubtful values** `bf_2` (calculated 13.3601), `bf_3` (calculated 13.2044): printed BF is
  nominal; paraxial focus of the printed (3-decimal index) data differs slightly at this position.
- Field: the patent prints this height for every position.
