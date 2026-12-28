# Zoom lens, 9 elements, 5.14 to 14.86 mm, f/2.8 to 4.5

- lens: US8902510B2/table-25
- source: US8902510B2
- example: Table 25, TABLE-US-00025 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 14.86
- f_number: 2.8 to 4.5
- half_field_deg: 46.5 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and optical
instrument using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.14 to
14.86 mm at f/2.8 to 4.5, with a half field of 46.5 to 17.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d18 | d22 |
|---|---|---|---|---|---|---|
| 1 | 5.14 | 2.8 | 46.5 | 23.214 | 8.541 | 0.529619 |
| 2 | 10.01 | 4.6 | 25.6 | 7.158 | 14.028 | 0.528808 |
| 3 | 14.86 | 4.5 | 17.6 | 1.625 | 19.494 | 0.52777 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.83 | 1.637 | 1.7725 / 49.6 | element 1 |
| 2 | 11.916 | 2.427 | air |  |
| 3 | 35.08 | 1.2 | 1.75501 / 51.2 | element 2, asphere |
| 4 | 10.97 | 2.422 | air | asphere |
| 5 | 54.804 | 1.2 | 1.72916 / 54.7 | element 3 |
| 6 | 13.355 | 4.078 | air |  |
| 7 | 19.133 | 2.326 | 1.84666 / 23.8 | element 4 |
| 8 | 56.141 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 7.183 | 2.148 | 1.48749 / 70.4 | element 5 |
| 11 | 61.161 | 0.5 | air |  |
| 12 | 20.601 | 1.697 | 1.497 / 81.6 | element 6, asphere |
| 13 | -41.681 | 0.262 | air | asphere |
| 14 | 20.23 | 2.463 | 1.497 / 81.6 | element 7 |
| 15 | -7.342 | 1 | 1.8061 / 40.7 | element 8 |
| 16 | 10.74 | 0.61 | air |  |
| 17 | 19.1 | 1.717 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -19.802 | d18 | air | asphere |
| 19 | infinity | 0.55 | 1.5168 / 64.2 |  |
| 20 | infinity | 2.02 | air |  |
| 21 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 6.249E-05 | 0 | 0 |
| 4 | 0 | 3.62E-05 | 0 | 0 |
| 12 | 0 | -5.518E-04 | -2.019E-05 | 0 |
| 13 | 0 | -4.738E-04 | -2.935E-05 | 4.923E-07 |
| 17 | 0 | 4.3E-04 | -1.017E-05 | 0 |
| 18 | 0 | 8.541E-04 | 1.609E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00025 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.5 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00025 or the text next to it |
| f_2 | focal length | position 2 | 10.01 | mm | 0.04 | printed | TABLE-US-00025 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.6 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00025 or the text next to it |
| f_3 | focal length | position 3 | 14.86 | mm | 0.0594 | printed | TABLE-US-00025 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.00743 | printed | TABLE-US-00025 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.6 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- The F-number of the intermediate position is printed as 4.6, larger than the 4.5 of the long end,
  which may be a printing error.
