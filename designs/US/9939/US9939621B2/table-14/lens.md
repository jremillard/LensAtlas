# Zoom lens, 9 elements, 10.2 to 29.4 mm, f/3.6 to 6.35

- lens: US9939621B2/table-14
- source: US9939621B2
- example: Table 14, TABLE-US-00014 in text.md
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
manufacturing the zoom lens". It has 9 elements and 6 aspheric surfaces. The focal length is 10.2 to
29.4 mm at f/3.6 to 6.35, with a half field of 38.8 to 15.6 degrees. The table gives 3 positions.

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
- Field: image heights up to 8.2.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 10.2 | 3.6 | 38.8 | 18.13 | 2.12 | 5.41 | 12.89042 |
| 2 | 18.6 | not given | not given | 6.61 | 7.29 | 8.01 | 12.943472 |
| 3 | 29.4 | 6.35 | 15.6 | 1.45 | 13.58 | 11.16 | 12.815716 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.892 | 0.8 | 1.745 / 52.4 | element 1 |
| 2 | 10.034 | 1.71 | air |  |
| 3 | 17.452 | 1 | 1.8512 / 40 | element 2, asphere |
| 4 | 9.307 | 0.98 | air | asphere |
| 5 | 12.455 | 2.27 | 2.0007 / 25.5 | element 3 |
| 6 | 26.745 | d6 | air |  |
| 7 | 15.912 | 1.59 | 1.638 / 61 | element 4 |
| 8 | -36.986 | 1.13 | air |  |
| 9 | -14.015 | 0.8 | 1.4978 / 82.6 | element 5, asphere |
| 10 | -36.732 | 1.15 | air |  |
| 11 | infinity | 0.9 | air | stop |
| 12 | 13.073 | 0.8 | 1.6133 / 35.8 | element 6 |
| 13 | 5.489 | 2.81 | 1.4978 / 82.6 | element 7 |
| 14 | -33.124 | d14 | air |  |
| 15 | -32.118 | 0.8 | 1.5452 / 63.7 | element 8, asphere |
| 16 | 43.926 | d16 | air | asphere |
| 17 | -77.198 | 2.73 | 1.6263 / 60.3 | element 9 |
| 18 | -16.492 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.232E-04 | -1.192E-06 | 9.574E-09 | -1.191E-11 |
| 4 | 0 | -9.802E-06 | -1.437E-06 | -1.507E-08 | -7.874E-11 |
| 9 | 0 | 2.704E-05 | 3.771E-06 | -1.175E-07 | 0 |
| 15 | 0 | 4.69E-04 | 3.43E-05 | -9.148E-07 | 0 |
| 16 | 0 | 6.793E-04 | 3.487E-05 | -8.133E-07 | 0 |
| 18 | 0 | 5.62E-05 | -1.305E-06 | 4.685E-09 | 7.83E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.2 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.89 | mm | 0.0516 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.8 deg, position 1 | 8.2 | mm | 0.164 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 18.6 | mm | 0.0744 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.89 | mm | 0.0516 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.89 | mm | 0.0516 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.6 deg, position 3 | 8.2 | mm | 0.164 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Image height 8.2 mm at position 2: no field angle is given for it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `ih_1` (calculated 7.89865), `ih_3` (calculated 8.50143): the printed height
  is that without distortion.
- **Doubtful values** `bf_2` (calculated 12.9435), `bf_3` (calculated 12.8157): printed BF is
  nominal; paraxial focus of the printed (3-decimal index) data differs slightly at this position.
- Field: the patent prints this height for every position.
