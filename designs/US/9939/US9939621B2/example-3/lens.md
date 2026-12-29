# Zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56 to 5.66

- lens: US9939621B2/example-3
- source: US9939621B2
- example: Example 3, TABLE-US-00003 in text.md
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
- Stop: surface 11.
- F-number: not given for every position. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 8.19.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.56 | 38.5 | 18.137 | 1.6 | 5.189 | 13.303709 |
| 2 | 18.663 | not given | not given | 7.139 | 6.535 | 7.498 | 13.306255 |
| 3 | 29.1 | 5.66 | 15.7 | 2.319 | 12.018 | 10.589 | 13.308762 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.55 | 0.8 | 1.603 / 65.44 | element 1 |
| 2 | 9.681 | 3.069 | air |  |
| 3 | 328.483 | 1 | 1.623 / 58.163 | element 2, asphere |
| 4 | 14.895 | 0.345 | air | asphere |
| 5 | 11.373 | 2.2 | 2.001 / 25.455 | element 3 |
| 6 | 16.225 | d6 | air |  |
| 7 | 17.158 | 2.493 | 1.619 / 63.854 | element 4, asphere |
| 8 | -13.864 | 0.157 | air |  |
| 9 | -13.612 | 0.8 | 1.648 / 33.723 | element 5 |
| 10 | -40.184 | 1.5 | air |  |
| 11 | infinity | 2.911 | air | stop |
| 12 | 17.888 | 0.8 | 1.583 / 46.422 | element 6 |
| 13 | 6.85 | 3.05 | 1.498 / 82.57 | element 7 |
| 14 | -29.219 | d14 | air |  |
| 15 | 62.039 | 0.8 | 1.623 / 58.163 | element 8, asphere |
| 16 | 11.5 | d16 | air | asphere |
| 17 | -26.508 | 2.9 | 1.583 / 59.46 | element 9, asphere |
| 18 | -11.123 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.154E-06 | 3.285E-06 | -2.143E-08 | 0 |
| 4 | 0 | -3.977E-06 | 3.056E-06 | 9.547E-09 | -4.065E-10 |
| 7 | 0 | -5.971E-05 | -1.038E-06 | 6.985E-08 | -1.544E-09 |
| 15 | 0 | 5.899E-04 | -2.242E-05 | 3.797E-07 | -1.428E-09 |
| 16 | 0 | 8.486E-04 | -2.24E-05 | 2.918E-07 | 0 |
| 17 | 0 | 9.517E-05 | 3.227E-06 | -6.273E-08 | 2.917E-10 |
| 18 | 0 | 9.73E-05 | 2.655E-06 | -3.199E-08 | 6.854E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.299 | mm | 0.0532 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.5 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 18.663 | mm | 0.0747 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.299 | mm | 0.0532 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.299 | mm | 0.0532 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.7 deg, position 3 | 8.19 | mm | 0.164 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 8.19 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `ih_1` (calculated 7.73365), `ih_3` (calculated 8.49249): the printed height
  is that without distortion.
- Field: the patent prints this height for every position.
