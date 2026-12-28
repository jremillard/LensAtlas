# Miniature camera lens, 7 elements, 7.33 mm, f/4.1

- lens: US9541730B2/example-6
- source: US9541730B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.33
- f_number: 4.1
- half_field_deg: 28.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.33 mm at f/4.1, with a half field of 28.6 degrees.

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
- Half field: 28.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.829 | 0.512 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | -6.136 | 0.02 | air | asphere |
| 3 | 5.874 | 0.214 | 1.6355 / 24 | element 2, asphere |
| 4 | 4.901 | 0.293 | air | asphere |
| 5 | 37.489 | 0.298 | 1.6355 / 24 | element 3, asphere |
| 6 | 23.846 | 0.256 | air | asphere |
| 7 | 4.515 | 0.669 | 1.5346 / 56.1 | element 4, asphere |
| 8 | 41.011 | 1.923 | air | asphere |
| 9 | 5.751 | 0.51 | 1.6355 / 24 | element 5, asphere |
| 10 | 5.095 | 0.607 | air | asphere |
| 11 | 8.203 | 1.236 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 5.378 | 0.995 | air | asphere |
| 13 | 36.754 | 0.547 | 1.5346 / 56.1 | element 7, asphere |
| 14 | 3.631 | 0.2 | air | asphere |
| 15 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.282 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.873E-02 | -1.109E-02 | -4.57E-03 | 5.137E-04 | 3.727E-03 | 1.298E-03 | -1.706E-03 |
| 2 | 0 | -8.151E-02 | 2.883E-02 | -4.255E-03 | -2.454E-03 | -6.209E-04 | 1.801E-04 | 1.428E-03 |
| 3 | 0 | -7.671E-02 | 4.679E-02 | -1.249E-02 | -3.5E-03 | 9.848E-04 | 8.817E-04 | -2.798E-04 |
| 4 | 0 | -4.097E-02 | 2.46E-02 | -6.438E-03 | -3.589E-03 | 2.222E-04 | -1.119E-04 | 2.542E-04 |
| 5 | 0 | -6.469E-02 | 1.564E-02 | 2.618E-03 | -8.544E-04 | -7.128E-04 | -6.448E-05 | 2.675E-04 |
| 6 | 0 | -4.461E-02 | 6.629E-04 | 3.31E-03 | 3.01E-04 | -2.561E-04 | 4.397E-05 | -1.793E-07 |
| 7 | 0 | 5.814E-03 | -1.035E-02 | 4.677E-03 | -1.371E-04 | -2.909E-03 | 1.885E-03 | -4.024E-04 |
| 8 | 0 | -7.255E-03 | 1.787E-03 | -8.541E-04 | -3.526E-03 | 2.579E-03 | -7.317E-04 | 5.89E-05 |
| 9 | 0 | -2.248E-02 | 5.783E-04 | -2.28E-03 | -4.753E-04 | 7.297E-04 | -2.31E-04 | 2.496E-05 |
| 10 | 0 | -1.82E-02 | -1.371E-03 | -3.74E-06 | 2.744E-05 | 1.287E-05 | 2.924E-06 | -6.523E-07 |
| 11 | 0 | -2.33E-02 | 9.404E-04 | 1.272E-04 | 1.381E-06 | 8.022E-07 | 2.478E-07 | -7.384E-08 |
| 12 | 0 | -1.368E-02 | -5.267E-04 | 2.149E-05 | 6.717E-06 | -9.85E-07 | -1.166E-07 | 1.921E-08 |
| 13 | 0 | -4.044E-02 | 8.363E-03 | -1.297E-03 | 1.043E-04 | -1.196E-05 | 1.664E-06 | -7.712E-08 |
| 14 | 0 | -4.735E-02 | 8.446E-03 | -1.735E-03 | 2.391E-04 | -2.016E-05 | 9.641E-07 | -2.056E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.33 | mm | 0.0293 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
