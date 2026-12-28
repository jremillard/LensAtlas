# Zoom lens, 6 elements, 3.71 to 17.47 mm, f/2.88 to 6.11

- lens: US7952811B2/embodiment-3
- source: US7952811B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 17.47
- f_number: 2.88 to 6.11
- half_field_deg: 47.82 to 12.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup device". It has 6
elements and 8 aspheric surfaces. The focal length is 3.71 to 17.47 mm at f/2.88 to 6.11, with a
half field of 47.82 to 12.58 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.88 | 47.82 | 16.769 | 2.852 | 2.692 |
| 2 | 7.98 | 4.11 | 26.05 | 6.229 | 8.286 | 2.757 |
| 3 | 17.47 | 6.11 | 12.58 | 1.6 | 20.432 | 1.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.933 | 1.05 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 7.17 | 1.948 | air | asphere |
| 3 | 7.776 | 1.6 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 12.67 | d4 | air | asphere |
| 5 | infinity | 0.5 | air | stop |
| 6 | 5.858 | 1.9 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -10.062 | 0.1 | air | asphere |
| 8 | 10.293 | 1.2 | 1.7945 / 45.4 | element 4 |
| 9 | -39.628 | 0.4 | 1.7552 / 27.5 | element 5 |
| 10 | 3.381 | d10 | air |  |
| 11 | 40.886 | 1.85 | 1.62263 / 58.2 | element 6, asphere |
| 12 | -11.909 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51872 / 64.2 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.51872 / 64.2 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.32881E-03 | -2.89704E-05 | 2.885E-07 | -1.13864E-09 |
| 2 | 0 | -1.52727E-04 | 8.73476E-05 | -3.14489E-06 | 2.87966E-08 |
| 3 | 0 | -1.58558E-03 | 5.64429E-05 | -1.46018E-06 | 1.84916E-08 |
| 4 | 0 | -1.07349E-03 | 3.48316E-05 | -1.04274E-06 | 1.84035E-08 |
| 6 | -2.78854 | -7.41696E-04 | -2.10556E-04 | -3.47834E-06 | -4.26293E-06 |
| 7 | 5.20688 | -7.61308E-04 | -9.30471E-05 | -3.01112E-05 | 7.58929E-07 |
| 11 | 0 | 1.05137E-03 | -7.59658E-05 | 3.83208E-06 | -9.45318E-08 |
| 12 | 0 | 1.80569E-03 | -9.26685E-05 | 3.6256E-06 | -8.20012E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 7.98 | mm | 0.0319 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 17.47 | mm | 0.0699 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
