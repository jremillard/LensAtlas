# Miniature camera lens, 3 elements, 2.784 mm, f/2.79

- lens: US8427759B2/example-3
- source: US8427759B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.784
- f_number: 2.79
- half_field_deg: 32.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.784 mm at f/2.79, with a half field of 32.15 degrees.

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
- Half field: 32.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1 | 0.425 | 1.5247 / 56.2 | element 1, asphere |
| 3 | 10.5 | 0.225 | air | asphere |
| 4 | -1.95 | 0.3 | 1.6142 / 26 | element 2, asphere |
| 5 | 13 | 0.42 | air | asphere |
| 6 | 1.267 | 0.67 | 1.5247 / 56.2 | element 3, asphere |
| 7 | 1.975 | 0.35 | air | asphere |
| 8 | infinity | 0.3 | 1.51633 / 64.2 |  |
| 9 | infinity | 0.5778 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.576999E-02 | 8.1729E-01 | -1.400075E+00 | 0 | 0 | 0 | 0 |
| 3 | 0 | -1.328168E-01 | 1.622385E+00 | -3.233796E+00 | 0 | 0 | 0 | 0 |
| 4 | 0 | -5.711823E-01 | 5.742309E+00 | -1.71977E+01 | 1.750999E+01 | 4.502805E-01 | 0 | 0 |
| 5 | 0 | -6.01548E-01 | 4.288483E+00 | -9.464158E+00 | 9.509792E+00 | -1.288798E+00 | 0 | 0 |
| 6 | -8.025975 | -7.341897E-02 | -3.577822E-01 | 1.143415E+00 | -1.888013E+00 | 1.747451E+00 | -8.718979E-01 | 1.823664E-01 |
| 7 | -1.243082 | -2.450392E-01 | 9.29942E-02 | -1.694575E-02 | -3.649049E-02 | 2.631459E-02 | -5.742159E-03 | -3.280138E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.784 | mm | 0.0111 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
