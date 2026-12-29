# Zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.56 to 5.66

- lens: US9939621B2/example-9
- source: US9939621B2
- example: Example 9, TABLE-US-00009 in text.md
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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.56 | 38.5 | 19.238 | 1.6 | 3.879 | 0.3 | 13.265425 |
| 2 | 20.399 | not given | not given | 6.325 | 7.004 | 7.526 | 0.525 | 13.226254 |
| 3 | 29.1 | 5.66 | 15.7 | 2.465 | 11.124 | 11.128 | 0.3 | 13.184738 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.214 | 0.8 | 1.603 / 65.44 | element 1 |
| 2 | 9.455 | 3.704 | air |  |
| 3 | 66.876 | 1 | 1.623 / 58.163 | element 2, asphere |
| 4 | 13.627 | 0.251 | air | asphere |
| 5 | 11.862 | 2.3 | 2.001 / 25.455 | element 3 |
| 6 | 16.694 | d6 | air |  |
| 7 | 17.515 | 2.406 | 1.623 / 58.163 | element 4, asphere |
| 8 | -9.943 | 0.8 | 1.603 / 38.028 | element 5 |
| 9 | -66.732 | 1.5 | air |  |
| 10 | infinity | 2.92 | air | stop |
| 11 | 17.632 | 0.8 | 1.583 / 46.422 | element 6 |
| 12 | 7.009 | 2.942 | 1.498 / 82.57 | element 7 |
| 13 | -32.172 | d13 | air |  |
| 14 | 50.543 | 0.8 | 1.623 / 58.163 | element 8, asphere |
| 15 | 11.2 | d15 | air | asphere |
| 16 | -39.592 | 2.522 | 1.583 / 59.46 | element 9, asphere |
| 17 | -13.816 | d17 | air | asphere |
| 18 | 1000 | 1.138 | 1.583 / 59.46 | element 10 |
| 19 | -185.156 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.574E-04 | 4.358E-06 | -2.353E-08 | 0 |
| 4 | 0 | -2.003E-04 | 4.247E-06 | -1.333E-09 | -3.237E-10 |
| 7 | 0 | -5.432E-05 | -7.941E-07 | 4.408E-08 | -9.972E-10 |
| 14 | 0 | -1.087E-04 | 1.017E-05 | -2.054E-07 | 2.789E-10 |
| 15 | 0 | 2.298E-05 | 9.118E-06 | -1.945E-07 | 0 |
| 16 | 0 | 1.332E-04 | -2.972E-07 | -1.673E-08 | 1.213E-11 |
| 17 | 0 | 1.279E-04 | 1.508E-07 | -1.498E-08 | -3.985E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.25 | mm | 0.057 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 20.399 | mm | 0.0816 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.25 | mm | 0.057 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.25 | mm | 0.057 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.7 deg, position 3 | 8.19 | mm | 0.164 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 8.19 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `bf_1` (calculated 13.2654), `bf_2` (calculated 13.2263), `bf_3` (calculated
  13.1847): printed BF 14.250 contradicts the table, whose paraxial focus is 13.18-13.27 while f
  matches.
- **Doubtful values** `ih_1` (calculated 7.72368), `ih_3` (calculated 8.49988): the printed height
  is that without distortion.
- Field: the patent prints this height for every position.
