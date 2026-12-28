# Zoom lens, 7 elements, 4.846 to 26.963 mm, f/2.9 to 7.34

- lens: US8004772B2/table-71
- source: US8004772B2
- example: Table 71, TABLE-US-00071 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.846 to 26.963
- f_number: 2.9 to 7.34
- half_field_deg: 39.61 to 7.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 3 aspheric surfaces. The focal length is 4.846 to 26.963 mm at f/2.9 to 7.34,
with a half field of 39.61 to 7.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.846 | 2.90201 | 39.6112 | 11.44 | 0.5529 | 5.1398 | 1.049224 |
| 2 | 10.4141 | 4.44683 | 19.573 | 2.8111 | 2.7579 | 8.3769 | 1.082204 |
| 3 | 26.9631 | 7.33626 | 7.6976 | 0.15 | 28.0785 | 0.296 | 0.983436 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.533 | 1.35 | 1.883 / 40.8 | element 1, asphere |
| 2 | 4.961 | 1.472 | air | asphere |
| 3 | 6.673 | 1.6 | 1.92287 / 18.9 | element 2 |
| 4 | 10.192 | d4 | air |  |
| 5 | 4.208 | 2 | 1.78129 / 58 | element 3, asphere |
| 6 | 9.608 | 0.5 | 1.64147 / 23.9 | element 4 |
| 7 | 3.585 | 0.48 | air |  |
| 8 | 7.931 | 0.5 | 1.75881 / 27.4 | element 5 |
| 9 | 4.136 | 2 | 1.60469 / 40.7 | element 6 |
| 10 | -14.129 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -154.557 | 1.6 | 1.60311 / 60.6 | element 7 |
| 13 | -16.645 | d13 | air |  |
| 14 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.5359E-04 | -5.06029E-06 | 7.20897E-08 | 0 |
| 2 | -1.59957 | 1.57219E-03 | 1.11451E-05 | -8.91772E-07 | 5.36076E-08 |
| 5 | -0.43378 | 2.7311E-06 | 5.63913E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.846 | mm | 0.0194 | printed | TABLE-US-00071 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.04922 | mm | 0.006 | printed | TABLE-US-00071 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6112 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00071 or the text next to it |
| f_2 | focal length | position 2 | 10.4141 | mm | 0.0417 | printed | TABLE-US-00071 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.0822 | mm | 0.006 | printed | TABLE-US-00071 or the text next to it |
| f_3 | focal length | position 3 | 26.9631 | mm | 0.108 | printed | TABLE-US-00071 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.98344 | mm | 0.0135 | printed | TABLE-US-00071 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `ih_1` (calculated 3.70872): printed image height (constant for all positions)
  is the sensor half diagonal; at the wide-angle limit it does not match the printed half angle
  through the real distortion (positions 2 and 3 do match).
