# Zoom lens, 9 elements, 10.2 to 29.4 mm, f/3.6 to 6.35

- lens: US9939621B2/table-15
- source: US9939621B2
- example: Table 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.2 to 29.4
- f_number: 3.6 to 6.35
- half_field_deg: 38.8 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing the zoom lens". It has 9 elements and 4 aspheric surfaces. The focal length is 10.2 to
29.4 mm at f/3.6 to 6.35, with a half field of 38.8 to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given for every position. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 8.2.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 10.2 | 3.6 | 38.8 | 17.84 | 1.61 | 6.5 | 12.589244 |
| 2 | 19.99 | not given | not given | 5.24 | 7.63 | 9.11 | 12.575102 |
| 3 | 29.4 | 6.35 | 15.6 | 1.15 | 12.53 | 12.31 | 12.588219 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.074 | 1 | 1.7678 / 49.7 | element 1 |
| 2 | 10.582 | 2.22 | air |  |
| 3 | 21.472 | 1 | 1.7766 / 48.7 | element 2 |
| 4 | 9.015 | 0.6 | air | asphere |
| 5 | 11.386 | 2.67 | 2.0006 / 25.5 | element 3 |
| 6 | 22.956 | d6 | air |  |
| 7 | 15.422 | 1.2 | 1.4978 / 82.6 | element 4, asphere |
| 8 | -460.71 | 1.48 | air |  |
| 9 | 9.744 | 0.6 | 1.8081 / 22.7 | element 5 |
| 10 | 6.869 | 1.2 | 1.883 / 40.8 | element 6 |
| 11 | 7.816 | 2.11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 14.686 | 1.63 | 1.4978 / 82.6 | element 7 |
| 14 | -19.11 | d14 | air |  |
| 15 | 10.782 | 0.8 | 1.6908 / 36.5 | element 8 |
| 16 | 7.017 | d16 | air | asphere |
| 17 | infinity | 2.5 | 1.7007 / 56.3 | element 9 |
| 18 | -28.026 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.642E-04 | -1.853E-07 | -1.249E-08 | -2.299E-10 |
| 7 | 0 | -1.148E-04 | 9.544E-07 | -2.877E-08 | -5.249E-10 |
| 16 | 0 | -2.139E-05 | 1.247E-06 | -5.518E-08 | 0 |
| 18 | 0 | 4.282E-05 | -1.969E-06 | 1.391E-08 | -3.253E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.58 | mm | 0.0503 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.8 deg, position 1 | 8.2 | mm | 0.164 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 19.99 | mm | 0.08 | printed | TABLE-US-00015 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.58 | mm | 0.0503 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | TABLE-US-00015 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.58 | mm | 0.0503 | printed | TABLE-US-00015 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.6 deg, position 3 | 8.2 | mm | 0.164 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Image height 8.2 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `ih_1` (calculated 7.85192), `ih_3` (calculated 8.39208): the printed height
  is that without distortion.
- Field: the patent prints this height for every position.
