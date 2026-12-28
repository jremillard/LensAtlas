# Zoom lens, 8 elements, 5.147 to 29.096 mm, f/3.29 to 5.65

- lens: US8325424B2/table-14
- source: US8325424B2
- example: Table 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.147 to 29.096
- f_number: 3.29 to 5.65
- half_field_deg: 39.65 to 7.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.147 to 29.096 mm at f/3.29 to 5.65,
with a half field of 39.65 to 7.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1474 | 3.29148 | 39.6524 | 0.5 | 13.9561 | 2.0691 | 5.5569 | 0.51916 |
| 2 | 12.2494 | 4.19974 | 17.0575 | 6.6544 | 5.065 | 6.3617 | 6.0767 | 0.485827 |
| 3 | 29.0958 | 5.64552 | 7.5686 | 14.2072 | 1.45 | 13.8957 | 2.5544 | 0.48694 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.96612 | 0.7 | 2.0017 / 20.6 | element 1 |
| 2 | 22.83794 | 2.8 | 1.72916 / 54.7 | element 2 |
| 3 | -69.62549 | d3 | air | asphere |
| 4 | -22.07623 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.75481 | 0.8642 | air | asphere |
| 6 | 7.35601 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 15.40257 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.47675 | 2 | 1.85976 / 40.6 | element 5, asphere |
| 10 | -30.9288 | 0.75 | 1.84666 / 23.8 | element 6 |
| 11 | 3.86195 | 0.65 | air |  |
| 12 | 37.07756 | 1.7 | 1.883 / 40.8 | element 7 |
| 13 | -13.24229 | d13 | air |  |
| 14 | -53.65745 | 1.75 | 1.72916 / 54.7 | element 8, asphere |
| 15 | -10.92395 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.10641E-05 | 4.57255E-08 | -8.67085E-10 | 5.11073E-12 |
| 4 | 0 | 2.91216E-04 | -3.21053E-06 | 1.77359E-08 | -2.2273E-11 |
| 5 | -4.07185 | 2.40517E-03 | -5.39975E-05 | 1.54921E-06 | -1.9802E-08 |
| 9 | -0.322033 | -2.27689E-04 | -5.46309E-06 | 1.381E-06 | 2.49143E-07 |
| 14 | 0 | -1.14847E-04 | 1.94114E-05 | -9.80977E-07 | 1.87787E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1474 | mm | 0.0206 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51923 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6524 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 12.2494 | mm | 0.049 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48599 | mm | 0.00612 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.0575 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 29.0958 | mm | 0.116 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.48733 | mm | 0.0145 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.5686 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
