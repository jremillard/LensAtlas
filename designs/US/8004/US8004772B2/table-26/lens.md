# Zoom lens, 8 elements, 6.002 to 28.373 mm, f/3.44 to 6.33

- lens: US8004772B2/table-26
- source: US8004772B2
- example: Table 26, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.002 to 28.373
- f_number: 3.44 to 6.33
- half_field_deg: 34.98 to 7.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 6.002 to 28.373 mm at f/3.44 to 6.33,
with a half field of 34.98 to 7.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.0022 | 3.4437 | 34.9812 | 14.2069 | 2.936 | 4.2102 | 0.461277 |
| 2 | 13.0594 | 5.55842 | 16.3974 | 4.6883 | 10.1917 | 3.6751 | 0.405634 |
| 3 | 28.3731 | 6.33102 | 7.6997 | 0.2 | 24.3632 | 2.9905 | 0.371709 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.42751 | 1 | 1.8047 / 41 | element 1, asphere |
| 2 | 6.64817 | 1.48 | air | asphere |
| 3 | 7.75447 | 1.6 | 1.92286 / 20.9 | element 2 |
| 4 | 10.50123 | d4 | air |  |
| 5 | 5.5357 | 1.5 | 1.80434 / 40.8 | element 3, asphere |
| 6 | -674.5214 | 0.3 | air |  |
| 7 | 10.79499 | 1.1 | 1.72916 / 54.7 | element 4 |
| 8 | -15.59648 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -15.59648 | 0.4 | 1.76182 / 26.6 | element 6 |
| 10 | 4 | 0.64 | air |  |
| 11 | 40.99489 | 1.1 | 1.80146 / 40.2 | element 7 |
| 12 | -40.99489 | 0.3 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -53.29376 | 1.33 | 1.68863 / 52.8 | element 8 |
| 15 | -12.58029 | d15 | air | asphere |
| 16 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.76012E-05 | 8.73773E-07 | 0 | 0 | 0 | 0 |
| 2 | -1.43352 | 6.73429E-04 | -1.70436E-07 | 1.25757E-07 | 3.13106E-08 | -1.68591E-09 | 3.01568E-11 |
| 5 | 0 | -4.98245E-04 | 4.02131E-06 | -1.18557E-05 | 2.68271E-06 | -2.79815E-07 | 1.08519E-08 |
| 15 | 0 | -3.33092E-05 | 2.24255E-05 | -2.42474E-06 | 1.37066E-07 | -2.99454E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.0022 | mm | 0.024 | printed | TABLE-US-00026 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.46119 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.9812 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 13.0594 | mm | 0.0522 | printed | TABLE-US-00026 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.40554 | mm | 0.00653 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 28.3731 | mm | 0.113 | printed | TABLE-US-00026 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37123 | mm | 0.0142 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
