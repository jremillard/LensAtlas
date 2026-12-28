# Zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.9

- lens: US10095011B2/table-37
- source: US10095011B2
- example: Table 37, TABLE-US-00037 in text.md
- type: zoom lens
- elements: 18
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

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 18 elements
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

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.9 | 42 | 2.828 | 20.819 | 7.37 | 37.500467 |
| 2 | 28.36 | 2.9 | 26.8 | 16.386 | 8.414 | 3.135 | 51.89116 |
| 3 | 48.5 | 2.9 | 16.3 | 31.349 | 1.1 | 1 | 69.888641 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 418.75 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 144.994 | 4.61 | 1.734 / 51.5 | element 2 |
| 3 | 502.019 | 0.15 | air |  |
| 4 | 58.067 | 5.007 | 1.741 / 52.7 | element 3 |
| 5 | 147.543 | d5 | air |  |
| 6 | 69.715 | 0.3 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 48.179 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 15.372 | 10.514 | air |  |
| 9 | -37.583 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 54.399 | 0.388 | air |  |
| 11 | 40.915 | 4.998 | 1.65412 / 39.7 | element 7 |
| 12 | -30.956 | 1.994 | air |  |
| 13 | -19.018 | 1 | 1.72916 / 54.7 | element 8 |
| 14 | 105.592 | 3.578 | 1.84666 / 23.8 | element 9 |
| 15 | -44.163 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 50.343 | 5.005 | 1.7725 / 49.5 | element 10 |
| 18 | -75.246 | 0.2 | air | asphere |
| 19 | 35.796 | 4.915 | 1.43875 / 95 | element 11 |
| 20 | -121.993 | 2.507 | air |  |
| 21 | -34.785 | 1.322 | 1.83481 / 42.7 | element 12 |
| 22 | 87.172 | d22 | air |  |
| 23 | 36.075 | 6.579 | 1.497 / 81.6 | element 13 |
| 24 | -41.808 | 1.797 | air |  |
| 25 | 1099.164 | 3 | 1.84666 / 23.8 | element 14 |
| 26 | 76.179 | 0.5 | 1.52972 / 42.7 | element 15 |
| 27 | 434.172 | 2.161 | air | asphere |
| 28 | -65.959 | 1.2 | 1.90366 / 31.3 | element 16 |
| 29 | 85.855 | 5.867 | 1.497 / 81.6 | element 17 |
| 30 | -37.279 | 1 | air |  |
| 31 | -258.747 | 3.869 | 1.72 / 43.7 | element 18 |
| 32 | -41.854 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.899E-05 | -3.814E-08 | 2.039E-10 | -5.984E-13 | 9.993E-16 |
| 18 | 0 | -2.121E-06 | -2.383E-09 | -9.869E-12 | 4.086E-14 | 0 |
| 27 | 0 | 2.609E-05 | 8.252E-09 | 4.088E-11 | -7.864E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00037 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.5 | mm | 0.15 | printed | TABLE-US-00037 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.0 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00037 or the text next to it |
| f_2 | focal length | position 2 | 28.36 | mm | 0.113 | printed | TABLE-US-00037 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.89 | mm | 0.208 | printed | TABLE-US-00037 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.8 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00037 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00037 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.89 | mm | 0.28 | printed | TABLE-US-00037 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.3 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
