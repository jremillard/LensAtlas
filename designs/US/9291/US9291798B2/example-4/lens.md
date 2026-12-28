# Miniature camera lens, 6 elements, 6.769 mm, f/2.4

- lens: US9291798B2/example-4
- source: US9291798B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.769
- f_number: 2.4
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 6.769 mm at f/2.4, with a half field of 41.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.185 | air | stop |
| 2 | 4.143 | 1.151 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -9.595 | 0.093 | air | asphere |
| 4 | 18.832 | 0.5 | 1.6142 / 25.58 | element 2, asphere |
| 5 | 3.909 | 0.615 | air | asphere |
| 6 | 9.711 | 0.743 | 1.5346 / 56.16 | element 3, asphere |
| 7 | 40.003 | 0.556 | air | asphere |
| 8 | -4 | 1.203 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -2.087 | 0.053 | air | asphere |
| 10 | 9.339 | 0.79 | 1.6142 / 25.58 | element 5, asphere |
| 11 | 4.868 | 0.741 | air | asphere |
| 12 | 6.116 | 1.045 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.542 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.564 / 51.3 |  |
| 15 | infinity | 0.747 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.21E-03 | -1.344E-03 | 2.102E-04 | -1.834E-04 | 0 | 0 | 0 |
| 3 | 0 | 9.089E-03 | -6.188E-03 | -8.021E-04 | 3.026E-04 | 0 | 0 | 0 |
| 4 | 0 | 1.356E-03 | 8.687E-05 | -2.835E-03 | 6.743E-04 | 0 | 0 | 0 |
| 5 | 0 | -1.38E-02 | 6.421E-03 | -2.27E-03 | 3.122E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.697E-02 | 1.118E-03 | -4.534E-04 | 1.247E-04 | 0 | 0 | 0 |
| 7 | 0 | -9.231E-03 | -4.131E-04 | -1.512E-04 | 6.095E-05 | 0 | 0 | 0 |
| 8 | 0 | 2.258E-03 | 2.354E-03 | -2.729E-05 | -1.322E-05 | 0 | 0 | 0 |
| 9 | -2.83 | -1.203E-02 | 2.072E-03 | 1.06E-04 | -1.255E-05 | -5.059E-07 | 2.375E-08 | 0 |
| 10 | 0 | -4.884E-04 | -6.555E-04 | 2.96E-05 | -3.614E-06 | 1.698E-07 | 0 | 0 |
| 11 | 0 | -6.509E-03 | -1.346E-04 | 5.936E-06 | -1.811E-07 | 1.739E-08 | -6.431E-10 | 0 |
| 12 | 0 | -1.584E-02 | 5.714E-04 | 7.833E-06 | -9.034E-07 | 1.272E-08 | 2.255E-10 | -5.148E-12 |
| 13 | -4.906 | -8.46E-03 | 4.204E-04 | -1.818E-05 | 4.686E-07 | -8.04E-09 | 1.149E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.769 | mm | 0.0271 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.1 deg | 5.992 | mm | 0.12 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
