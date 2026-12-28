# Miniature camera lens, 6 elements, 3.4 mm, f/2

- lens: US10310222B2/table-17
- source: US10310222B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.4
- f_number: 2
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Apple, Inc. from the patent "Imaging lens system". It has 6 elements and
12 aspheric surfaces. The focal length is 3.4 mm at f/2, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air |  |
| 2 | infinity | -0.15 | air | stop |
| 3 | 2.1748 | 0.445 | 1.545 / 56 | element 1, asphere |
| 4 | 5.78 | 0.3013 | air | asphere |
| 5 | 3.8696 | 0.254 | 1.64 / 23.5 | element 2, asphere |
| 6 | 1.9881 | 0.1001 | air | asphere |
| 7 | 3.6739 | 0.5747 | 1.545 / 56 | element 3, asphere |
| 8 | -29.8327 | 0.31 | air | asphere |
| 9 | -5.1126 | 0.4803 | 1.545 / 56 | element 4, asphere |
| 10 | 14.6872 | 0.1 | air | asphere |
| 11 | 1.2741 | 0.45 | 1.545 / 56 | element 5, asphere |
| 12 | 4.3153 | 0.2492 | air | asphere |
| 13 | 1.35 | 0.4736 | 1.545 / 56 | element 6, asphere |
| 14 | 0.9443 | 0.4246 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.000826 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.17114E-03 | 1.27088E-02 | -1.29786E-02 | 1.57762E-03 | -1.35311E-03 | 1.60702E-03 | 0 |
| 4 | 0 | -4.4499E-02 | 3.42718E-02 | -5.32181E-02 | 4.08889E-02 | -4.42642E-02 | 2.03239E-02 | 0 |
| 5 | 0 | -2.27544E-01 | 1.02731E-01 | -1.15209E-02 | -8.80825E-02 | 4.84886E-02 | -3.30751E-03 | 0 |
| 6 | 0 | -2.21474E-01 | 1.2495E-01 | -1.56472E-02 | -6.98633E-02 | 5.08563E-02 | -1.12968E-02 | 0 |
| 7 | 0 | -1.43567E-02 | -3.47267E-02 | 5.54434E-02 | -5.22529E-02 | 1.81502E-02 | -2.2103E-03 | 0 |
| 8 | 0 | 1.5108E-02 | -2.45473E-02 | 1.53177E-03 | 3.65131E-03 | -1.23565E-02 | 4.35622E-03 | 0 |
| 9 | 0 | -1.69569E-02 | 4.62799E-02 | -2.02428E-02 | -7.52965E-02 | 1.5075E-01 | -1.1988E-01 | 4.35945E-02 |
| 10 | 0 | -5.3974E-01 | 6.22267E-01 | -5.18306E-01 | 2.74857E-01 | -6.61238E-02 | -3.71488E-03 | 4.94593E-03 |
| 11 | -1 | -2.14945E-01 | 2.56593E-01 | -3.0897E-01 | 2.03488E-01 | -7.83501E-02 | 1.72419E-02 | -1.97129E-03 |
| 12 | 0 | 2.97719E-01 | -3.19603E-01 | 1.43355E-01 | -2.97407E-02 | -9.19077E-04 | 1.78255E-03 | -3.27004E-04 |
| 13 | -1 | -2.83537E-01 | 5.92051E-02 | 3.30343E-02 | -2.95176E-02 | 1.07906E-02 | -2.25606E-03 | 2.7817E-04 |
| 14 | -1 | -3.75554E-01 | 1.96637E-01 | -8.15183E-02 | 2.44442E-02 | -4.85618E-03 | 6.00085E-04 | -4.2914E-05 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -5.95775E-03 | 0 |
| 10 | -6.70823E-04 | 0 |
| 11 | 8.98207E-05 | 0 |
| 12 | 1.94546E-05 | 1.19759E-08 |
| 13 | -1.88103E-05 | 5.36844E-07 |
| 14 | 1.5499E-06 | -1.98194E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
