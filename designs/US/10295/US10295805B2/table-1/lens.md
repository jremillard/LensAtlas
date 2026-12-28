# Zoom lens, 16 elements, 11.25 to 17.7 mm, f/2.8

- lens: US10295805B2/table-1
- source: US10295805B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.25 to 17.7
- f_number: 2.8
- half_field_deg: 52.6 to 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zooming optical system". It has 16 elements and
4 aspheric surfaces. The focal length is 11.25 to 17.7 mm at f/2.8, with a half field of 52.6 to
38.4 degrees. The table gives 3 positions.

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
| 1 | 11.25 | 2.8 | 52.6 | 12.448 | 4.429 | 10.392 | 38.140406 |
| 2 | 14 | 2.8 | 45.3 | 7.614 | 11.146 | 5.652 | 42.127032 |
| 3 | 17.7 | 2.8 | 38.4 | 3.125 | 16.949 | 1.162 | 48.877342 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 272.344 | 2.8 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 26.784 | 6.553 | air |  |
| 3 | 125.855 | 1.746 | 1.78 / 50.9 | element 2 |
| 4 | 22.068 | 0.2 | 1.52972 / 42.7 | element 3 |
| 5 | 24.792 | 8.1 | air | asphere |
| 6 | -35.314 | 1.968 | 1.81 / 37.2 | element 4 |
| 7 | 248.89 | 1.512 | air |  |
| 8 | 58.206 | 8.505 | 1.54732 / 46 | element 5 |
| 9 | -13.791 | 1.919 | 1.85 / 44 | element 6 |
| 10 | -35.848 | d10 | air |  |
| 11 | 93.549 | 4.713 | 1.56732 / 42.8 | element 7 |
| 12 | -17.723 | 1.3 | 1.816 / 46.6 | element 8 |
| 13 | -45.971 | 0.2 | air |  |
| 14 | 73.588 | 2.38 | 1.56406 / 46.3 | element 9 |
| 15 | -181.972 | 2.484 | air |  |
| 16 | -211.824 | 2.315 | 1.497 / 81.6 | element 10 |
| 17 | -46.263 | d17 | air |  |
| 18 | infinity | 2.508 | air | stop |
| 19 | -40.99 | 1.35 | 1.804 / 46.6 | element 11 |
| 20 | 24.622 | 3.39 | 1.84666 / 23.8 | element 12 |
| 21 | 16468.03 | d21 | air |  |
| 22 | 22.432 | 5.634 | 1.43875 / 95 | element 13 |
| 23 | -35.188 | 0.467 | air |  |
| 24 | -64.205 | 1.35 | 1.84666 / 23.8 | element 14 |
| 25 | 37.567 | 5.468 | 1.497 / 81.6 | element 15 |
| 26 | -28.517 | 0.15 | air |  |
| 27 | -199.129 | 2 | 1.51633 / 64.1 | element 16, asphere |
| 28 | -62.238 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -11.636 | 4.186E-05 | -1.186E-07 | 3.434E-10 | -5.617E-13 | 4.229E-16 |
| 5 | 0.055 | 7.196E-05 | -3.796E-07 | 1.912E-09 | -8.408E-12 | 0 |
| 27 | 0 | -9.87E-05 | -3.859E-07 | 1.285E-09 | 6.79E-12 | 2.725E-14 |
| 28 | 2.202 | -6.747E-05 | -3.336E-07 | 2.692E-09 | -5.199E-12 | 4.675E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.25 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.14 | mm | 0.153 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.6 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.13 | mm | 0.169 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 45.3 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.88 | mm | 0.196 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 38.4 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
