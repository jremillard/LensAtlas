# Zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.56 to 5.66

- lens: US9939621B2/example-8
- source: US9939621B2
- example: Example 8, TABLE-US-00008 in text.md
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

| position | focal length | F-number | half field (deg) | d6 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.56 | 38.5 | 19.18 | 1.002 | 2.53 | 12.861043 |
| 2 | 19.073 | not given | not given | 7.156 | 4.723 | 7.777 | 12.84864 |
| 3 | 29.1 | 5.66 | 15.7 | 1.819 | 8.893 | 11.898 | 12.857949 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.364 | 0.8 | 1.697 / 55.46 | element 1, asphere |
| 2 | 10.676 | 3.644 | air | asphere |
| 3 | 92.728 | 0.8 | 1.623 / 58.163 | element 2, asphere |
| 4 | 11.362 | 0.3 | air | asphere |
| 5 | 11.589 | 2.116 | 2.001 / 25.458 | element 3 |
| 6 | 17.859 | d6 | air |  |
| 7 | 19.709 | 4 | 1.498 / 82.57 | element 4, asphere |
| 8 | -10.373 | 0.8 | 1.593 / 35.271 | element 5 |
| 9 | -17.799 | 4.717 | air |  |
| 10 | infinity | 3.881 | air | stop |
| 11 | 14.096 | 0.8 | 1.702 / 41.018 | element 6 |
| 12 | 8.189 | 2.4 | 1.498 / 82.57 | element 7 |
| 13 | -29.442 | d13 | air |  |
| 14 | -173.316 | 0.8 | 1.532 / 48.779 | element 8 |
| 15 | 6.986 | 1 | 1.689 / 31.16 | element 9 |
| 16 | 9.416 | d16 | air | asphere |
| 17 | -65.07 | 2.43 | 1.497 / 81.558 | element 10 |
| 18 | -13.885 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.895E-05 | -8.057E-08 | 1.203E-09 |
| 2 | 0 | 1.352E-04 | -2.937E-07 | -1.567E-08 |
| 3 | 0 | -9.934E-05 | 8.829E-07 | -4.475E-09 |
| 4 | 0 | -2.433E-04 | 2.518E-06 | 1.027E-08 |
| 7 | 0 | -7.257E-05 | -3.785E-07 | 1.817E-08 |
| 16 | 0 | 1.393E-04 | -4.903E-07 | -1.723E-08 |
| 18 | 0 | -1.372E-05 | 4.08E-08 | -1.307E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.8 | mm | 0.0552 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 19.073 | mm | 0.0763 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.8 | mm | 0.0552 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.8 | mm | 0.0552 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.7 deg, position 3 | 8.19 | mm | 0.164 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Image height 8.19 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `bf_1` (calculated 12.861), `bf_2` (calculated 12.8486), `bf_3` (calculated
  12.8579): printed BF 13.800 contradicts the table, whose paraxial focus is 12.85-12.86 at all
  positions while f matches.
- **Doubtful value** `ih_1` (calculated 7.69035): the printed height is that without distortion.
- Field: the patent prints this height for every position.
