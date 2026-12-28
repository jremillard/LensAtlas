# Zoom lens, 8 elements, 4.581 to 21.688 mm, f/2.91 to 6.13

- lens: US8004772B2/table-11
- source: US8004772B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.581 to 21.688
- f_number: 2.91 to 6.13
- half_field_deg: 43.63 to 9.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 6 aspheric surfaces. The focal length is 4.581 to 21.688 mm at f/2.91 to 6.13,
with a half field of 43.63 to 9.99 degrees. The table gives 3 positions.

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
| 1 | 4.5814 | 2.90996 | 43.6298 | 13.7226 | 2.4562 | 3.7582 | 0.415968 |
| 2 | 10.3126 | 4.76998 | 20.5699 | 4.3 | 9.4832 | 3.2161 | 0.379256 |
| 3 | 21.6875 | 6.12631 | 9.9939 | 0.2 | 21.8879 | 2.6372 | 0.402166 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 277.611 | 1.06 | 1.8047 / 41 | element 1, asphere |
| 2 | 5.186 | 1.732 | air | asphere |
| 3 | 9.154 | 1.98 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 17.36 | d4 | air |  |
| 5 | 5.094 | 1.55 | 1.8729 / 40.8 | element 3, asphere |
| 6 | 117.925 | 0.15 | air |  |
| 7 | 16.28 | 1.05 | 1.72916 / 54.7 | element 4 |
| 8 | -13.605 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -13.605 | 0.4 | 1.76182 / 26.6 | element 6 |
| 10 | 3.748 | 0.583 | air |  |
| 11 | 28.274 | 1.03 | 1.6968 / 55.5 | element 7 |
| 12 | -16.705 | 0.4 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -116.084 | 1.407 | 1.68863 / 52.8 | element 8, asphere |
| 15 | -12.245 | d15 | air | asphere |
| 16 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.16032E-06 | 1.36006E-06 | -2.35032E-08 | 9.64467E-12 | 0 | 0 |
| 2 | -1.21146 | 9.42719E-04 | 8.2248E-06 | -3.73153E-06 | 2.89294E-07 | -9.56885E-09 | 1.15064E-10 |
| 3 | 0 | 1.96871E-04 | 9.09412E-06 | -2.42115E-06 | 1.68578E-07 | -5.27161E-09 | 6.24497E-11 |
| 5 | 0 | -5.8969E-04 | -2.66456E-05 | -4.67652E-06 | 2.49299E-06 | -4.37504E-07 | 2.60253E-08 |
| 14 | 0 | 3.98783E-04 | -4.87903E-05 | 2.32347E-06 | 4.49831E-08 | -3.64603E-09 | 0 |
| 15 | 0 | 4.95733E-04 | -5.52926E-05 | 4.07254E-06 | -8.39574E-08 | -3.60474E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5814 | mm | 0.0183 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.41591 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.6298 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 10.3126 | mm | 0.0413 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37912 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 21.6875 | mm | 0.0868 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.40176 | mm | 0.0108 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
