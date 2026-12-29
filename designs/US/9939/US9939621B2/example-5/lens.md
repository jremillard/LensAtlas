# Zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56 to 5.66

- lens: US9939621B2/example-5
- source: US9939621B2
- example: Example 5, TABLE-US-00005 in text.md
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
| 1 | 10.3 | 3.56 | 38.5 | 18.352 | 1.6 | 5.209 | 13.294953 |
| 2 | 18.707 | not given | not given | 7.209 | 6.675 | 7.356 | 13.293148 |
| 3 | 29.1 | 5.66 | 15.7 | 2.442 | 12.11 | 10.609 | 13.287564 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.142 | 0.8 | 1.603 / 65.44 | element 1 |
| 2 | 9.905 | 2.982 | air |  |
| 3 | 210.317 | 1 | 1.623 / 58.163 | element 2, asphere |
| 4 | 14.471 | 0.351 | air | asphere |
| 5 | 11.109 | 2.232 | 2.001 / 25.455 | element 3 |
| 6 | 15.535 | d6 | air |  |
| 7 | 12.853 | 0.8 | 1.689 / 31.16 | element 4, asphere |
| 8 | 9.651 | 2.483 | 1.498 / 82.57 | element 5 |
| 9 | -25.272 | 1.5 | air |  |
| 10 | infinity | 2.982 | air | stop |
| 11 | 38.663 | 2.959 | 1.498 / 82.57 | element 6 |
| 12 | -7.387 | 0.8 | 1.583 / 46.422 | element 7 |
| 13 | -18.053 | d13 | air |  |
| 14 | 62.59 | 0.8 | 1.623 / 58.163 | element 8, asphere |
| 15 | 11.5 | d15 | air | asphere |
| 16 | -30.304 | 2.9 | 1.583 / 59.46 | element 9, asphere |
| 17 | -11.634 | d17 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.701E-06 | 3.172E-06 | -2.105E-08 | 0 |
| 4 | 0 | -3.719E-06 | 3.592E-06 | -2.523E-09 | -2.835E-10 |
| 7 | 0 | -8.356E-05 | -4.804E-08 | 3.953E-08 | -1.452E-09 |
| 14 | 0 | 5.37E-04 | -1.971E-05 | 5.561E-07 | -1.276E-08 |
| 15 | 0 | 7.313E-04 | -1.349E-05 | 7.835E-08 | 0 |
| 16 | 0 | 9.44E-05 | 2.643E-06 | -5.709E-08 | 2.373E-10 |
| 17 | 0 | 1.188E-04 | 1.67E-06 | -2.423E-08 | -1.067E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.299 | mm | 0.0532 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 18.707 | mm | 0.0748 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.299 | mm | 0.0532 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.298 | mm | 0.0532 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.7 deg, position 3 | 8.19 | mm | 0.164 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 8.19 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `ih_1` (calculated 7.73767), `ih_3` (calculated 8.51686): the printed height
  is that without distortion.
- Field: the patent prints this height for every position.
