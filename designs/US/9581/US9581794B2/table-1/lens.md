# Zoom lens, 10 elements, 5.44 to 62.73 mm, f/2.9 to 6.15

- lens: US9581794B2/table-1
- source: US9581794B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.44 to 62.73
- f_number: 2.9 to 6.15
- half_field_deg: 40.54 to 4.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by HOYA CORPORATION from the patent "Zoom lens system". It has 10 elements and 6
aspheric surfaces. The focal length is 5.44 to 62.73 mm at f/2.9 to 6.15, with a half field of 40.54
to 4.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.44 | 2.9 | 40.54 | 1 | 21.08 | 5.03 | 4.94 | 1.147998 |
| 2 | 19.1 | 4.26 | 13.61 | 12.08 | 6.42 | 8.09 | 11.94 | 1.149997 |
| 3 | 62.73 | 6.15 | 4.17 | 24.49 | 1.42 | 24.57 | 11.68 | 1.146676 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.54 | 1 | 2.001 / 29.13 | element 1 |
| 2 | 18.836 | 0.25 | air |  |
| 3 | 19.626 | 3.9 | 1.618 / 63.39 | element 2 |
| 4 | -199.208 | d4 | air |  |
| 5 | -51.485 | 0.7 | 1.83481 / 42.72 | element 3 |
| 6 | 6.892 | 2.42 | air |  |
| 7 | 10.121 | 0.8 | 1.54358 / 55.71 | element 4, asphere |
| 8 | 5.958 | 0.27 | air | asphere |
| 9 | 13.561 | 1.58 | 1.94594 / 17.98 | element 5 |
| 10 | 44.529 | d10 | air |  |
| 11 | infinity | 0.6 | air | stop in the patent, stop |
| 12 | 7.966 | 1.39 | 1.72916 / 54.67 | 11 in the patent, element 6 |
| 13 | 17.087 | 0.1 | air | 12 in the patent |
| 14 | 5.946 | 2.7 | 1.618 / 63.39 | 13 in the patent, element 7 |
| 15 | 11.642 | 0.63 | 2.001 / 29.13 | 14 in the patent, element 8 |
| 16 | 3.909 | 0.19 | air | 15 in the patent |
| 17 | 4.3 | 1.26 | 1.54358 / 55.71 | 16 in the patent, element 9, asphere |
| 18 | 29.697 | d18 | air | 17 in the patent, asphere |
| 19 | 53.076 | 2.12 | 1.54358 / 55.71 | 18 in the patent, element 10, asphere |
| 20 | -26.921 | d20 | air | 19 in the patent, asphere |
| 21 | infinity | 0.8 | 1.5168 / 64.2 | 20 in the patent |
| 22 | infinity | d22 | air | 21 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -3.61448E-03 | 8.47569E-05 | 2.71025E-06 | -1.4672E-07 | 1.72652E-09 |
| 8 | 0 | -4.60675E-03 | 1.26269E-04 | -7.63689E-07 | -4.14066E-08 | 0 |
| 17 | 0 | -4.60928E-05 | -1.92458E-05 | -5.34394E-05 | 1.19607E-05 | -9.45659E-07 |
| 18 | 0 | 9.93073E-04 | -4.00682E-05 | -4.48547E-05 | 1.15048E-05 | -1.03925E-06 |
| 19 | 0 | -4.55437E-05 | -9.46827E-05 | 3.61419E-06 | -1.94645E-08 | -1.20756E-09 |
| 20 | 0 | -1.42966E-07 | -1.00837E-04 | 4.60042E-06 | -8.0725E-08 | 1.82643E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.44 | mm | 0.0218 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.15 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.54 deg, position 1 | 3.76 | mm | 0.0752 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 19.1 | mm | 0.0764 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.15 | mm | 0.00955 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.61 deg, position 2 | 4.6 | mm | 0.092 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 62.73 | mm | 0.251 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.15 | mm | 0.0314 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.17 deg, position 3 | 4.6 | mm | 0.092 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
