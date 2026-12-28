# Miniature camera lens, 3 elements, 2.755 mm, f/2.86

- lens: US8018662B2/example-5
- source: US8018662B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.755
- f_number: 2.86
- half_field_deg: 32.42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.755 mm at f/2.86, with a half field of 32.42 degrees.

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
| 2 | 1.136 | 0.435 | 1.5247 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 21.881 | 0.4174 | air | 2 in the patent, asphere |
| 4 | -1.364 | 0.28 | 1.6142 / 26 | 3 in the patent, element 2, asphere |
| 5 | 42.459 | 0.2957 | air | 4 in the patent, asphere |
| 6 | 0.773 | 0.592 | 1.5247 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 1.173 | 0.5 | air | 6 in the patent, asphere |
| 8 | infinity | 0.3 | 1.5168 / 64.2 | 7 in the patent |
| 9 | infinity | 0.438 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.02300818 | -1.391323E-01 | 4.194751E-01 | -4.926605E+00 | 1.386314E+01 | -2.049117E+01 | 0 | 0 |
| 3 | 0 | -5.392317E-01 | 2.460317E+00 | -2.156797E+01 | 8.275563E+01 | -1.669028E+02 | 1.29854E+02 | 0 |
| 4 | 0 | -1.867897E+00 | 1.037025E+01 | -5.117494E+01 | 1.744121E+02 | -3.057382E+02 | 2.117918E+02 | 0 |
| 5 | 0 | -2.632083E+00 | 1.22226E+01 | -3.987763E+01 | 8.906143E+01 | -1.046172E+02 | 5.00212E+01 | 0 |
| 6 | -5.156252 | -5.703766E-01 | 4.540397E-01 | -2.528004E-01 | 1.0218E-01 | -3.841394E-02 | 3.092324E-02 | -1.130705E-02 |
| 7 | -2.78563 | -4.282945E-01 | 2.568931E-01 | -6.094984E-02 | -7.551341E-02 | 6.798319E-02 | -2.065826E-02 | 1.609322E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.755 | mm | 0.011 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
