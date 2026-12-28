# Zoom lens, 16 elements, 11.25 to 17.7 mm, f/2.9

- lens: US10295805B2/table-25
- source: US10295805B2
- example: Table 25, TABLE-US-00025 in text.md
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
| 1 | 11.25 | 2.9 | 52.7 | 13.885 | 1.666 | 10.394 | 37.722311 |
| 2 | 14 | 2.9 | 45.3 | 8.026 | 8.374 | 6.033 | 41.091244 |
| 3 | 17.7 | 2.9 | 38.2 | 2.822 | 15.192 | 1.483 | 46.643701 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.085 | 2.8 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 26.216 | 6.167 | air |  |
| 3 | 86.76 | 1.7 | 1.72916 / 54.7 | element 2 |
| 4 | 18.186 | 0.2 | 1.52972 / 42.7 | element 3 |
| 5 | 19.805 | 8.746 | air | asphere |
| 6 | -40.482 | 1.952 | 1.81 / 35.4 | element 4 |
| 7 | 188.291 | 1.5 | air |  |
| 8 | 57.177 | 8.426 | 1.54154 / 47 | element 5 |
| 9 | -15.395 | 1.5 | 1.82 / 46.6 | element 6 |
| 10 | -35.964 | d10 | air |  |
| 11 | 68.53 | 7.242 | 1.5673 / 42.8 | element 7 |
| 12 | -17.874 | 1.3 | 1.82 / 46.3 | element 8 |
| 13 | -65.091 | 0.2 | air |  |
| 14 | 119.348 | 2.106 | 1.58733 / 41.4 | element 9 |
| 15 | -198.635 | 2.511 | air |  |
| 16 | 297.62 | 2.735 | 1.497 / 81.6 | element 10 |
| 17 | -43.21 | d17 | air |  |
| 18 | infinity | 2.508 | air | stop |
| 19 | -41.613 | 1.3 | 1.804 / 46.6 | element 11 |
| 20 | 24.884 | 3.8 | 1.84666 / 23.8 | element 12 |
| 21 | -726.885 | d21 | air |  |
| 22 | 22.286 | 5.547 | 1.43875 / 95 | element 13 |
| 23 | -38.164 | 0.124 | air |  |
| 24 | -97.229 | 1.3 | 1.84666 / 23.8 | element 14 |
| 25 | 31.047 | 5.493 | 1.497 / 81.6 | element 15 |
| 26 | -31.242 | 0.15 | air |  |
| 27 | 37034.214 | 1.449 | 1.51633 / 64.1 | element 16, asphere |
| 28 | -135.641 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.874E-05 | -1.158E-07 | 3.322E-10 | -5.358E-13 | 3.883E-16 |
| 5 | -0.356 | 7.396E-05 | -4.141E-07 | 2.135E-09 | -6.792E-12 | 0 |
| 27 | 0 | -7.407E-05 | -3.939E-07 | 2.197E-09 | 8.97E-12 | -2.774E-14 |
| 28 | 0 | -4.488E-05 | -3.44E-07 | 3.148E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.25 | mm | 0.045 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.72 | mm | 0.151 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.7 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.09 | mm | 0.164 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 45.3 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.64 | mm | 0.187 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 38.2 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
