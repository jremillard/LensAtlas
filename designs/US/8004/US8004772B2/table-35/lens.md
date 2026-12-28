# Zoom lens, 6 elements, 4.983 to 23.215 mm, f/2.97 to 6.12

- lens: US8004772B2/table-35
- source: US8004772B2
- example: Table 35, TABLE-US-00035 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.983 to 23.215
- f_number: 2.97 to 6.12
- half_field_deg: 38.2 to 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 4.983 to 23.215 mm at f/2.97 to 6.12,
with a half field of 38.2 to 8.9 degrees. The table gives 3 positions.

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
| 1 | 4.9826 | 2.96523 | 38.2008 | 14.2459 | 2.6393 | 4.403 | 0.908673 |
| 2 | 11.0055 | 4.88875 | 18.4701 | 5.5449 | 11.7655 | 1.9277 | 0.864487 |
| 3 | 23.2154 | 6.11703 | 8.9029 | 0.2 | 23.1698 | 2.5015 | 0.893748 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.56 | 1.06 | 1.8528 / 39 | element 1 |
| 2 | 5.547 | 1.504 | air | asphere |
| 3 | 8.646 | 1.75 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 14.381 | d4 | air |  |
| 5 | 4.396 | 2.5 | 1.80359 / 40.8 | element 3, asphere |
| 6 | -115.814 | 0 | air |  |
| 7 | -115.814 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.793 | 0.477 | air |  |
| 9 | 14.691 | 1.144 | 1.7725 / 49.6 | element 5 |
| 10 | -16.773 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 79.019 | 1.334 | 1.60602 / 57.4 | element 6, asphere |
| 13 | -14.682 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.11955 | 9.72575E-04 | 5.28421E-06 | -3.33441E-06 | 2.8317E-07 | -9.76538E-09 | 1.18913E-10 |
| 3 | 0 | 2.96666E-04 | 4.70617E-06 | -2.23721E-06 | 1.71468E-07 | -5.48027E-09 | 6.24905E-11 |
| 5 | -0.221945 | -3.12123E-04 | 4.68008E-06 | -3.33833E-06 | 2.42304E-07 | 0 | 0 |
| 12 | 0 | -5.07858E-04 | 1.16247E-05 | -1.11086E-06 | 1.55636E-07 | -9.6091E-10 | 0 |
| 13 | 0 | -4.92557E-04 | -2.33283E-06 | 7.70699E-07 | 4.54566E-08 | 2.00412E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.9826 | mm | 0.0199 | printed | TABLE-US-00035 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.90869 | mm | 0.006 | printed | TABLE-US-00035 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.2008 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00035 or the text next to it |
| f_2 | focal length | position 2 | 11.0055 | mm | 0.044 | printed | TABLE-US-00035 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.86454 | mm | 0.006 | printed | TABLE-US-00035 or the text next to it |
| f_3 | focal length | position 3 | 23.2154 | mm | 0.0929 | printed | TABLE-US-00035 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.89389 | mm | 0.0116 | printed | TABLE-US-00035 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
