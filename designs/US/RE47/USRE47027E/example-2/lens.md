# Miniature camera lens, 5 elements, 4.3 mm, f/2.8

- lens: USRE47027E/example-2
- source: USRE47027E
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 2.8
- half_field_deg: 33.72
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.3 mm at f/2.8, with a half field of 33.72 degrees.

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
- Half field: 33.72 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop in the patent, stop |
| 2 | 1.914 | 0.8 | 1.5346 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | -4.55 | 0.0316 | air | 2 in the patent, asphere |
| 4 | 13.532 | 0.341 | 1.6142 / 25.6 | 3 in the patent, element 2, asphere |
| 5 | 2.004 | 0.487 | air | 4 in the patent, asphere |
| 6 | 50 | 0.461 | 1.5346 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | -15.274 | 0.231 | air | 6 in the patent, asphere |
| 8 | -2.309 | 0.66 | 1.5346 / 56.2 | 7 in the patent, element 4, asphere |
| 9 | -1.155 | 0.03 | air | 8 in the patent, asphere |
| 10 | 70 | 1.06 | 1.5346 / 56.2 | 9 in the patent, element 5, asphere |
| 11 | 1.531 | 0.38 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 | 11 in the patent |
| 13 | infinity | 0.622 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.05 | 2.815E-03 | 1.44E-02 | -3.03E-02 | 0 | 0 | 0 |
| 3 | 0 | 4.41E-02 | -7.01E-02 | 3.583E-03 | 0 | 0 | 0 |
| 4 | -41 | -2.05E-02 | 5.17E-02 | -7.66E-02 | 3.52E-02 | 0 | 0 |
| 5 | 0 | -9.62E-02 | 1.891E-01 | -1.906E-01 | 1.289E-01 | -3.43E-02 | 0 |
| 6 | 147 | -9.32E-02 | -2.63E-02 | 4.7E-02 | -1.86E-02 | 1.19E-02 | 0 |
| 7 | 0 | -7.15E-02 | 1.61E-02 | -3.81E-02 | 1.32E-02 | 5.08E-03 | 0 |
| 8 | 1.38 | 6.86E-02 | 1.84E-02 | -3.5E-02 | 9.312E-03 | 2.952E-03 | 0 |
| 9 | -2.7 | -3.83E-02 | 1.52E-02 | 1.21E-02 | -7.534E-03 | 1.282E-03 | 0 |
| 10 | 0 | -9.02E-02 | 1.266E-02 | 3.429E-03 | -9.405E-04 | 0 | 0 |
| 11 | -7.2 | -5.29E-02 | 1.555E-02 | -4.154E-03 | 6.797E-04 | -6.219E-05 | 2.232E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces.
- The aperture stop stands 0.14 mm behind the vertex of surface 1.
