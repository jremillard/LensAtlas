# Zoom lens, 5 elements, 4.37 to 17.5 mm, f/2.42 to 5.46

- lens: US7978420B2/embodiment-5
- source: US7978420B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.37 to 17.5
- f_number: 2.42 to 5.46
- half_field_deg: 41.6 to 12.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 5 elements
and 8 aspheric surfaces. The focal length is 4.37 to 17.5 mm at f/2.42 to 5.46, with a half field of
41.6 to 12.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.37 | 2.42 | 41.6 | 15.012 | 3.829 | 2.254 | 0.025084 |
| 2 | 8.75 | 3.49 | 23.42 | 6.362 | 9.399 | 1.769 | 0.012502 |
| 3 | 17.5 | 5.46 | 12.02 | 1.5 | 18.991 | 1.945 | 0.012383 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.54 | 0.8 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 5.103 | 1.746 | air | asphere |
| 3 | 9.279 | 1.654 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 16.7998 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.074 | 1.7 | 1.59201 / 67.02 | element 3, asphere |
| 7 | -17.247 | 0.987 | air | asphere |
| 8 | 9.735 | 0.407 | 1.82114 / 24.06 | element 4 |
| 9 | 4.025 | d9 | air | asphere |
| 10 | 21.957 | 1.65 | 1.76802 / 49.24 | element 5, asphere |
| 11 | -22.241 | d11 | air |  |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.72 | air |  |
| 14 | infinity | 0.5 | 1.56883 / 56.04 |  |
| 15 | infinity | 0.6 | air |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 10.24 | -4.92E-05 | 2.1891E-06 | -1.6397E-07 | 1.6125E-09 |
| 2 | -0.30385 | -9.64E-04 | 5.8364E-05 | -1.8936E-06 | -4.4796E-09 |
| 3 | 0.01254 | -1.3033E-03 | 5.8469E-05 | -1.7293E-06 | 2.1331E-08 |
| 4 | -17.061 | -7.5263E-04 | 3.9884E-05 | -1.6551E-06 | 2.8336E-08 |
| 6 | -0.43956 | -8.5258E-05 | -6.4319E-06 | 0 | 0 |
| 7 | -34.326 | 3.7531E-05 | -1.2747E-06 | 0 | 0 |
| 9 | 0.91029 | -1.6236E-04 | 4.7102E-05 | 0 | 0 |
| 10 | 0 | -4.522E-04 | 3.1656E-05 | -1.3471E-06 | 2.2038E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.37 | mm | 0.0175 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 8.75 | mm | 0.035 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
