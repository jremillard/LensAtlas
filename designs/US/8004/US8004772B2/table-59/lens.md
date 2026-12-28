# Zoom lens, 7 elements, 3.9 to 18.726 mm, f/2.8 to 6.12

- lens: US8004772B2/table-59
- source: US8004772B2
- example: Table 59, TABLE-US-00059 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.9 to 18.726
- f_number: 2.8 to 6.12
- half_field_deg: 46.52 to 10.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 3 aspheric surfaces. The focal length is 3.9 to 18.726 mm at f/2.8 to 6.12,
with a half field of 46.52 to 10.99 degrees. The table gives 3 positions.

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
| 1 | 3.8997 | 2.802 | 46.5205 | 11.44 | 1.2672 | 3.6647 | 1.025009 |
| 2 | 10.4303 | 5.33669 | 19.4974 | 2.9456 | 11.9186 | 1.118 | 1.001391 |
| 3 | 18.7259 | 6.11778 | 10.9872 | 0.15 | 21.1596 | 1.4849 | 1.010235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.774 | 1.35 | 1.883 / 40.8 | element 1, asphere |
| 2 | 4.593 | 1.669 | air | asphere |
| 3 | 7.058 | 1.6 | 1.92287 / 18.9 | element 2 |
| 4 | 11.928 | d4 | air |  |
| 5 | 4.185 | 2 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 10.879 | 0.5 | 1.64769 / 33.8 | element 4 |
| 7 | 3.661 | 0.48 | air |  |
| 8 | 8.249 | 0.5 | 1.76183 / 26.5 | element 5 |
| 9 | 3.979 | 2 | 1.60311 / 60.6 | element 6 |
| 10 | -10.518 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 45.651 | 1.6 | 1.60311 / 60.6 | element 7 |
| 13 | -23.914 | d13 | air |  |
| 14 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.18638E-04 | -4.73036E-06 | 3.76995E-08 | 0 |
| 2 | -1.47866 | 1.64875E-03 | 1.0215E-05 | -4.99629E-07 | 2.42134E-08 |
| 5 | -0.449065 | -9.97316E-05 | 1.40893E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8997 | mm | 0.0156 | printed | TABLE-US-00059 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.02501 | mm | 0.006 | printed | TABLE-US-00059 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.5205 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00059 or the text next to it |
| f_2 | focal length | position 2 | 10.4303 | mm | 0.0417 | printed | TABLE-US-00059 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.00139 | mm | 0.006 | printed | TABLE-US-00059 or the text next to it |
| f_3 | focal length | position 3 | 18.7259 | mm | 0.0749 | printed | TABLE-US-00059 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.01023 | mm | 0.00936 | printed | TABLE-US-00059 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `ih_1` (no ray gets through): printed image height (constant for all positions)
  is the sensor half diagonal; at the wide-angle limit it does not match the printed half angle
  through the real distortion (positions 2 and 3 do match).
