# Zoom lens, 6 elements, 39.3 to 102.1 mm, f/3.62 to 8.04

- lens: US5528429A/embodiment-1
- source: US5528429A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 102.1
- f_number: 3.62 to 8.04
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camara Kabushiki Kaisha from the patent "High-magnification zoom lens
system". It has 6 elements and 6 aspheric surfaces. The focal length is 39.3 to 102.1 mm at f/3.62
to 8.04. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 3.62 | not given | 1.5 | 14.148 | 7.90279 |
| 2 | 55 | 4.75 | not given | 6.815 | 8.833 | 19.817624 |
| 3 | 102.1 | 8.04 | not given | 13.574 | 2.074 | 55.113687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.637 | 1.5 | 1.80741 / 31.59 | element 1, asphere |
| 2 | -32.135 | 0.5 | air |  |
| 3 | 38.081 | 2 | 1.5168 / 64.2 | element 2, asphere |
| 4 | -177.382 | d4 | air |  |
| 5 | 22.727 | 2.5 | 1.84506 / 23.66 | element 3, asphere |
| 6 | 17.03 | 4.276 | air | asphere |
| 7 | -727.876 | 4.9 | 1.52307 / 58.57 | element 4 |
| 8 | -14.259 | 2.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -25.302 | 2.758 | 1.5834 / 30.23 | element 5, asphere |
| 11 | -20.895 | 3.298 | air | asphere |
| 12 | -13.697 | 1 | 1.6779 / 55.38 | element 6 |
| 13 | -124.022 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 2.2545E-06 | 0 | 4.1368E-08 | 0 | -9.5522E-11 | 0 |
| 3 | 0 | 0 | 3.5042E-06 | 0 | 2.6666E-08 | 0 | -5.9025E-10 | 0 |
| 5 | 0 | 0 | -1.2417E-04 | 0 | -9.7074E-07 | 0 | 1.2044E-09 | 0 |
| 6 | 0 | 0 | -1.0076E-04 | 0 | -1.4758E-06 | 0 | 2.4553E-08 | 0 |
| 10 | 0 | -4.2559E-04 | 2.435E-04 | -4.1374E-05 | 4.4517E-06 | 7.3797E-08 | -4.5062E-08 | -4.2551E-10 |
| 11 | 0 | -4.0645E-04 | 1.4149E-04 | -1.2074E-05 | -2.4598E-07 | 3.9639E-08 | 4.1323E-08 | -6.6676E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -2.4177E-13 | 0 | -1.7429E-15 | 0 | 0 | 0 | 0 |
| 3 | -2.5201E-12 | 0 | 5.4898E-14 | 0 | 0 | 0 | 0 |
| 5 | 6.6132E-11 | 0 | -1.5556E-12 | 0 | 0 | 0 | 0 |
| 6 | -2.1049E-10 | 0 | -1.626E-12 | 0 | 6.5829E-16 | 0 | 5.8947E-17 |
| 10 | 3.3908E-10 | 7.9128E-12 | -2.0278E-12 | 6.0303E-16 | 6.4064E-16 | 1.0109E-16 | 1.1619E-17 |
| 11 | 1.0617E-10 | 3.0611E-11 | -1.393E-12 | -1.5678E-15 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102.1 | mm | 0.408 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
