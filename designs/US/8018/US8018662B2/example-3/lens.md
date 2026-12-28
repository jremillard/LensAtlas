# Miniature camera lens, 3 elements, 2.755 mm, f/2.85

- lens: US8018662B2/example-3
- source: US8018662B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.755
- f_number: 2.85
- half_field_deg: 32.42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.755 mm at f/2.85, with a half field of 32.42 degrees.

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
- Half field: 32.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop in the patent, stop |
| 2 | 1.001 | 0.435 | 1.5247 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 5.28 | 0.4001 | air | 2 in the patent, asphere |
| 4 | -1.336 | 0.28 | 1.6142 / 26 | 3 in the patent, element 2, asphere |
| 5 | 35.726 | 0.273 | air | 4 in the patent, asphere |
| 6 | 0.783 | 0.592 | 1.5247 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 1.268 | 0.5 | air | 6 in the patent, asphere |
| 8 | infinity | 0.3 | 1.5168 / 64.2 | 7 in the patent |
| 9 | infinity | 0.438 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1385921 | -1.105327E-01 | 4.341908E-01 | -4.539008E+00 | 1.358329E+01 | -2.220118E+01 | 0 | 0 |
| 3 | 0 | -4.750056E-01 | 2.515805E+00 | -2.200691E+01 | 8.149431E+01 | -1.689783E+02 | 1.35545E+02 | 0 |
| 4 | 0 | -1.889448E+00 | 9.971419E+00 | -5.14465E+01 | 1.72727E+02 | -3.092295E+02 | 2.261174E+02 | 0 |
| 5 | 0 | -2.682545E+00 | 1.226094E+01 | -3.987432E+01 | 8.895554E+01 | -1.046861E+02 | 5.158349E+01 | 0 |
| 6 | -5.613991 | -5.825126E-01 | 4.770209E-01 | -2.430452E-01 | 1.108924E-01 | -3.246531E-02 | 3.111906E-02 | -1.768331E-02 |
| 7 | -2.130209 | -4.614729E-01 | 2.65365E-01 | -5.695514E-02 | -7.639584E-02 | 6.733014E-02 | -2.054796E-02 | 2.128754E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.755 | mm | 0.011 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
