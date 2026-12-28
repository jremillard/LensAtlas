# Zoom lens, 6 elements, 4.38 to 20.61 mm, f/2.48 to 6.42

- lens: US7978420B2/embodiment-3
- source: US7978420B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.38 to 20.61
- f_number: 2.48 to 6.42
- half_field_deg: 42.87 to 10.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 4.38 to 20.61 mm at f/2.48 to 6.42, with a half field
of 42.87 to 10.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.38 | 2.48 | 42.87 | 14.425 | 3.758 | 2.384 | 0.031667 |
| 2 | 9.49 | 3.8 | 22.39 | 5.477 | 10.376 | 1.5 | -0.00738 |
| 3 | 20.61 | 6.42 | 10.6 | 0.7 | 21.871 | 1.6 | 0.002486 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.054 | 0.8 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 5.024 | 1.694 | air | asphere |
| 3 | 8.3652 | 1.906 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 14.8327 | d4 | air | asphere |
| 5 | 5 | 1.669 | 1.62263 / 58.16 | element 3, asphere |
| 6 | -33.55 | 0.1 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 14.486 | 1.631 | 1.83481 / 42.72 | element 4 |
| 9 | -5.082 | 0.4 | 1.68893 / 31.16 | element 5 |
| 10 | 4.299 | d10 | air | asphere |
| 11 | 23.268 | 1.65 | 1.76802 / 49.24 | element 6 |
| 12 | -28.8603 | d12 | air |  |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.56883 / 56.04 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.7584 | -6.0635E-05 | 6.2461E-06 | -1.6799E-07 | 1.1851E-09 |
| 2 | -0.60905 | -6.2646E-04 | 6.155E-05 | -1.3463E-06 | 2.5444E-09 |
| 3 | 0.54261 | -1.1723E-03 | 5.0401E-05 | -1.6284E-06 | 2.1009E-08 |
| 4 | -7.2854 | -6.4089E-04 | 3.9042E-05 | -1.4072E-06 | 2.121E-08 |
| 5 | 0.51964 | -1.7492E-03 | -1.2615E-04 | -1.3862E-06 | -1.2258E-06 |
| 6 | 43.818 | -8.9783E-04 | -1.0566E-06 | -6.6201E-06 | -4.426E-07 |
| 10 | 0.88173 | 1.7989E-03 | -3.0656E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.38 | mm | 0.0175 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 9.49 | mm | 0.038 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 20.61 | mm | 0.0824 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
