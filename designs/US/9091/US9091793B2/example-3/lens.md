# Miniature camera lens, 3 elements, 2.62 mm, f/2.6

- lens: US9091793B2/example-3
- source: US9091793B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.62
- f_number: 2.6
- half_field_deg: 33.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.62 mm at f/2.6, with a half field of 33.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air |  |
| 2 | 1.091 | 0.472 | 1.5351 / 56.1 | element 1, asphere |
| 3 | 10.865 | 0.421 | air | asphere |
| 4 | -1.217 | 0.28 | 1.5837 / 30.1 | element 2, asphere |
| 5 | 10 | 0.242 | air | asphere |
| 6 | 0.821 | 0.743 | 1.5351 / 56.1 | element 3, asphere |
| 7 | 1.777 | 0.2 | air | asphere |
| 8 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 9 | infinity | 0.582 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.9 | 4.158E-01 | -4.115E-01 | -1.068E+00 | 3.734E+00 | -5.274E+00 | 0 | 0 |
| 3 | 0.02677 | -2.415E-01 | -3.388E-01 | 7.147E-01 | -2.887E+00 | -2.448E+00 | 0 | 0 |
| 4 | -8.493 | -1.418E+00 | -8.091E-02 | 3.469E+01 | -1.962E+02 | 4.734E+02 | -4.435E+02 | 0 |
| 5 | -300 | -2.073E+00 | 7.373E+00 | -1.509E+01 | 2.079E+01 | -1.333E+01 | 1.611E+00 | 0 |
| 6 | -6.31 | -5.243E-01 | 6.774E-01 | -5.148E-01 | 1.492E-01 | -1.744E-03 | 0 | 0 |
| 7 | 0.3344 | -3.967E-01 | 1.381E-01 | -7.118E-03 | -2.04E-02 | -1.287E-02 | 1.41E-02 | -3.796E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.62 | mm | 0.0105 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
