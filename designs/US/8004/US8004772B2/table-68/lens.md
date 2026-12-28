# Zoom lens, 7 elements, 4.304 to 23.994 mm, f/2.92 to 7.22

- lens: US8004772B2/table-68
- source: US8004772B2
- example: Table 68, TABLE-US-00068 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.304 to 23.994
- f_number: 2.92 to 7.22
- half_field_deg: 43.87 to 8.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 3 aspheric surfaces. The focal length is 4.304 to 23.994 mm at f/2.92 to 7.22,
with a half field of 43.87 to 8.63 degrees. The table gives 3 positions.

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
| 1 | 4.3036 | 2.92255 | 43.8656 | 11.44 | 0.9832 | 4.5442 | 1.050739 |
| 2 | 10.4658 | 5.16214 | 19.5147 | 3.5088 | 10.2556 | 2.6796 | 1.061243 |
| 3 | 23.9944 | 7.21745 | 8.6343 | 0.15 | 26.1962 | 1.3884 | 1.017529 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.954 | 1.35 | 1.883 / 40.8 | element 1, asphere |
| 2 | 4.687 | 1.468 | air | asphere |
| 3 | 6.819 | 1.6 | 1.92287 / 18.9 | element 2 |
| 4 | 11.042 | d4 | air |  |
| 5 | 4.17 | 2 | 1.77632 / 52.6 | element 3, asphere |
| 6 | 10.887 | 0.5 | 1.64619 / 31.8 | element 4 |
| 7 | 3.663 | 0.48 | air |  |
| 8 | 8.276 | 0.5 | 1.76287 / 27.7 | element 5 |
| 9 | 4.018 | 2 | 1.60281 / 56 | element 6 |
| 10 | -11.076 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -90.896 | 1.6 | 1.60311 / 60.6 | element 7 |
| 13 | -17.486 | d13 | air |  |
| 14 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.44936E-04 | -4.544E-06 | 5.72566E-08 | 0 |
| 2 | -1.4888 | 1.58237E-03 | 2.31084E-06 | -5.39884E-07 | 4.21354E-08 |
| 5 | -0.435869 | -7.86886E-05 | -3.25838E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3036 | mm | 0.0172 | printed | TABLE-US-00068 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.05074 | mm | 0.006 | printed | TABLE-US-00068 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.8656 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00068 or the text next to it |
| f_2 | focal length | position 2 | 10.4658 | mm | 0.0419 | printed | TABLE-US-00068 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.06124 | mm | 0.006 | printed | TABLE-US-00068 or the text next to it |
| f_3 | focal length | position 3 | 23.9944 | mm | 0.096 | printed | TABLE-US-00068 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.01753 | mm | 0.012 | printed | TABLE-US-00068 or the text next to it |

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
