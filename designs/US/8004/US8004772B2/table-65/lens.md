# Zoom lens, 7 elements, 4.715 to 22.479 mm, f/2.83 to 6.42

- lens: US8004772B2/table-65
- source: US8004772B2
- example: Table 65, TABLE-US-00065 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.715 to 22.479
- f_number: 2.83 to 6.42
- half_field_deg: 39.11 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 3 aspheric surfaces. The focal length is 4.715 to 22.479 mm at f/2.83 to 6.42,
with a half field of 39.11 to 9.1 degrees. The table gives 3 positions.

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
| 1 | 4.7145 | 2.82795 | 39.1095 | 11.44 | 0.8955 | 4.8353 | 1.039315 |
| 2 | 10.4216 | 4.62162 | 19.4169 | 3.4367 | 8.6718 | 4.4019 | 1.005782 |
| 3 | 22.4791 | 6.42143 | 9.1025 | 0.15 | 24.7468 | 1.6804 | 0.972752 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.182 | 1.35 | 1.883 / 40.8 | element 1, asphere |
| 2 | 4.699 | 1.887 | air | asphere |
| 3 | 7.07 | 1.6 | 1.92287 / 18.9 | element 2 |
| 4 | 10.878 | d4 | air |  |
| 5 | 4.251 | 2 | 1.7725 / 49.6 | element 3, asphere |
| 6 | 8.928 | 0.5 | 1.64769 / 33.8 | element 4 |
| 7 | 3.698 | 0.48 | air |  |
| 8 | 8.665 | 0.5 | 1.76183 / 26.5 | element 5 |
| 9 | 4.04 | 2 | 1.60311 / 60.6 | element 6 |
| 10 | -12.326 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 26.454 | 1.6 | 1.60311 / 60.6 | element 7 |
| 13 | -48.996 | d13 | air |  |
| 14 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.62205E-04 | -5.63958E-06 | 3.53569E-08 | 0 |
| 2 | -1.52605 | 1.70369E-03 | 2.17529E-05 | -5.40577E-07 | 8.14121E-09 |
| 5 | -0.435512 | -8.4445E-07 | 3.99899E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7145 | mm | 0.0189 | printed | TABLE-US-00065 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.03932 | mm | 0.006 | printed | TABLE-US-00065 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.1095 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00065 or the text next to it |
| f_2 | focal length | position 2 | 10.4216 | mm | 0.0417 | printed | TABLE-US-00065 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.00578 | mm | 0.006 | printed | TABLE-US-00065 or the text next to it |
| f_3 | focal length | position 3 | 22.4791 | mm | 0.0899 | printed | TABLE-US-00065 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.97275 | mm | 0.0112 | printed | TABLE-US-00065 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
