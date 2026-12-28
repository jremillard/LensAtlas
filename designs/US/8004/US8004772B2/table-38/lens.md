# Zoom lens, 6 elements, 4.52 to 25.497 mm, f/2.92 to 7.49

- lens: US8004772B2/table-38
- source: US8004772B2
- example: Table 38, TABLE-US-00038 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.52 to 25.497
- f_number: 2.92 to 7.49
- half_field_deg: 41.36 to 7.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 6 aspheric surfaces. The focal length is 4.52 to 25.497 mm at f/2.92 to 7.49,
with a half field of 41.36 to 7.98 degrees. The table gives 3 positions.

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
| 1 | 4.5204 | 2.92132 | 41.3621 | 14.3758 | 2.2899 | 4.5197 | 0.904646 |
| 2 | 11.0121 | 5.03801 | 18.1278 | 4.8086 | 11.5361 | 2.2129 | 0.881094 |
| 3 | 25.4968 | 7.49395 | 7.9812 | 0.2 | 25.6839 | 1.6481 | 0.858735 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.268 | 1.06 | 1.8528 / 39 | element 1, asphere |
| 2 | 5.431 | 1.504 | air | asphere |
| 3 | 8.758 | 1.75 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 14.381 | d4 | air |  |
| 5 | 4.348 | 2.5 | 1.80359 / 40.8 | element 3, asphere |
| 6 | 154.36 | 0 | air |  |
| 7 | 154.36 | 0.4 | 1.80518 / 25.5 | element 4 |
| 8 | 3.786 | 0.477 | air |  |
| 9 | 12.801 | 1.144 | 1.7725 / 49.6 | element 5 |
| 10 | -16.773 | 0.3 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -21.934 | 1.334 | 1.60602 / 57.4 | element 6, asphere |
| 13 | -8.75 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.92866E-06 | -2.59806E-07 | 0 | 0 | 0 | 0 |
| 2 | -1.12457 | 9.6524E-04 | 7.72275E-06 | -3.45452E-06 | 2.84301E-07 | -9.70703E-09 | 1.17484E-10 |
| 3 | 0 | 2.90216E-04 | 7.3056E-06 | -2.22065E-06 | 1.70191E-07 | -5.52242E-09 | 6.43532E-11 |
| 5 | -0.232994 | -3.3763E-04 | 2.7987E-06 | -3.71831E-06 | 3.04308E-07 | 0 | 0 |
| 12 | 0 | -3.9827E-04 | 1.52053E-05 | -8.64592E-07 | 2.48416E-07 | -4.83203E-09 | 0 |
| 13 | 0 | 1.48124E-04 | -1.28334E-05 | 2.23453E-06 | 2.99201E-08 | 1.47871E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5204 | mm | 0.0181 | printed | TABLE-US-00038 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.90466 | mm | 0.006 | printed | TABLE-US-00038 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.3621 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00038 or the text next to it |
| f_2 | focal length | position 2 | 11.0121 | mm | 0.044 | printed | TABLE-US-00038 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88115 | mm | 0.006 | printed | TABLE-US-00038 or the text next to it |
| f_3 | focal length | position 3 | 25.4968 | mm | 0.102 | printed | TABLE-US-00038 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.8589 | mm | 0.0127 | printed | TABLE-US-00038 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
