# Zoom lens, 19 elements, 16.48 to 48.5 mm, f/2.9

- lens: US10095011B2/table-17
- source: US10095011B2
- example: Table 17, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 2.9
- half_field_deg: 42 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 19 elements
and 3 aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/2.9, with a half field of 42 to
16.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d23 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.9 | 42 | 2.931 | 21.82 | 7.37 | 37.500137 |
| 2 | 28.36 | 2.9 | 26.8 | 16.289 | 8.716 | 3.172 | 51.166483 |
| 3 | 48.5 | 2.9 | 16.3 | 32.202 | 1.178 | 1.132 | 66.989856 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 371.451 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 124.307 | 5.041 | 1.7725 / 49.6 | element 2 |
| 3 | 427.574 | 0.15 | air |  |
| 4 | 58.075 | 5.575 | 1.7725 / 49.6 | element 3 |
| 5 | 143.096 | d5 | air |  |
| 6 | 77.634 | 0.3 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 52.381 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 15.605 | 10.4 | air |  |
| 9 | -39.419 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 53.009 | 0.514 | air |  |
| 11 | 40.187 | 5.038 | 1.65412 / 39.7 | element 7 |
| 12 | -30.468 | 1.658 | air |  |
| 13 | -19.612 | 1 | 1.72916 / 54.7 | element 8 |
| 14 | 124.288 | 3.221 | 1.84666 / 23.8 | element 9 |
| 15 | -45.338 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 50.915 | 1.289 | 1.84666 / 23.8 | element 10 |
| 18 | 42.429 | 4.275 | 1.83481 / 42.7 | element 11 |
| 19 | -67.601 | 0.2 | air | asphere |
| 20 | 39.622 | 3.524 | 1.497 / 81.6 | element 12 |
| 21 | 423.705 | 3.069 | air |  |
| 22 | -35.056 | 1.2 | 1.883 / 40.8 | element 13 |
| 23 | 106.997 | d23 | air |  |
| 24 | 33.962 | 7.381 | 1.497 / 81.6 | element 14 |
| 25 | -41.041 | 1 | air |  |
| 26 | -4518.851 | 2.5 | 1.84666 / 23.8 | element 15 |
| 27 | 78.977 | 0.5 | 1.52972 / 42.7 | element 16 |
| 28 | 335.441 | 2.247 | air | asphere |
| 29 | -63.564 | 1 | 1.90366 / 31.3 | element 17 |
| 30 | 81.792 | 5.9 | 1.497 / 81.6 | element 18 |
| 31 | -35.394 | 1 | air |  |
| 32 | -255.429 | 5.753 | 1.744 / 44.8 | element 19 |
| 33 | -40.624 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.81E-05 | -3.74E-08 | 1.881E-10 | -5.421E-13 | 8.606E-16 |
| 19 | 0 | -2.784E-06 | 9.257E-11 | -1.393E-11 | 7.134E-14 | 0 |
| 28 | 0 | 2.817E-05 | 5.01E-09 | 5.942E-11 | -1.443E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.5 | mm | 0.15 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 28.36 | mm | 0.113 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.16 | mm | 0.205 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.8 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66.99 | mm | 0.268 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.3 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
