# Zoom lens, 16 elements, 11.25 to 17.7 mm, f/2.9

- lens: US10295805B2/table-5
- source: US10295805B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.25 to 17.7
- f_number: 2.9
- half_field_deg: 52.7 to 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zooming optical system". It has 16 elements and
4 aspheric surfaces. The focal length is 11.25 to 17.7 mm at f/2.9, with a half field of 52.7 to
38.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d17 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 11.25 | 2.9 | 52.7 | 14.431 | 1.898 | 9.415 | 37.720653 |
| 2 | 14 | 2.9 | 45.2 | 8.329 | 8.022 | 5.538 | 41.214019 |
| 3 | 17.7 | 2.9 | 38.2 | 2.852 | 13.852 | 1.487 | 46.993136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 243.216 | 2.8 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 26.713 | 7.038 | air |  |
| 3 | 227.332 | 1.7 | 1.72916 / 54.7 | element 2 |
| 4 | 21.689 | 0.2 | 1.52972 / 42.7 | element 3 |
| 5 | 23.963 | 8.45 | air | asphere |
| 6 | -36.137 | 1.972 | 1.81 / 35.4 | element 4 |
| 7 | -3310.327 | 1.5 | air |  |
| 8 | 58.989 | 7.978 | 1.5408 / 47.2 | element 5 |
| 9 | -14.401 | 2 | 1.82 / 46.6 | element 6 |
| 10 | -34.589 | d10 | air |  |
| 11 | 74.39 | 5.32 | 1.57269 / 43.5 | element 7 |
| 12 | -19.012 | 1.3 | 1.82 / 46.3 | element 8 |
| 13 | -59.238 | 0.2 | air |  |
| 14 | 84.857 | 2.128 | 1.55477 / 48.7 | element 9 |
| 15 | -475.665 | 2.722 | air |  |
| 16 | 635.198 | 2.497 | 1.497 / 81.6 | element 10 |
| 17 | -48.263 | d17 | air |  |
| 18 | infinity | 2.508 | air | stop |
| 19 | -38.807 | 1.35 | 1.804 / 46.6 | element 11 |
| 20 | 22.029 | 4.837 | 1.84666 / 23.8 | element 12 |
| 21 | -845.682 | d21 | air |  |
| 22 | 21.126 | 5.715 | 1.43875 / 95 | element 13 |
| 23 | -37.174 | 0.243 | air |  |
| 24 | -75.44 | 1.35 | 1.84666 / 23.8 | element 14 |
| 25 | 31.97 | 5.003 | 1.497 / 81.6 | element 15 |
| 26 | -40.122 | 0.15 | air |  |
| 27 | 195.221 | 1.996 | 1.51633 / 64.1 | element 16, asphere |
| 28 | -78.6 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.895E-05 | -1.099E-07 | 3.083E-10 | -4.884E-13 | 3.526E-16 |
| 5 | -0.153 | 6.699E-05 | -3.709E-07 | 1.726E-09 | -6.625E-12 | 0 |
| 27 | 0 | -2.12E-05 | -1.343E-07 | 9.204E-10 | 6.746E-14 | 5.515E-15 |
| 28 | 0 | 8.805E-06 | -6.277E-08 | 1.005E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.25 | mm | 0.045 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.72 | mm | 0.151 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.7 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.22 | mm | 0.165 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 45.2 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.99 | mm | 0.188 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 38.2 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
