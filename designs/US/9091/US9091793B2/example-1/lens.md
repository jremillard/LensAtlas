# Miniature camera lens, 3 elements, 2.8 mm, f/2.6

- lens: US9091793B2/example-1
- source: US9091793B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.6
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.8 mm at f/2.6, with a half field of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air |  |
| 2 | 1.219 | 0.533 | 1.5351 / 56.1 | element 1, asphere |
| 3 | 270.628 | 0.392 | air | asphere |
| 4 | -1.892 | 0.319 | 1.5837 / 30.1 | element 2, asphere |
| 5 | 1.953 | 0.245 | air | asphere |
| 6 | 0.714 | 0.71 | 1.5351 / 56.1 | element 3, asphere |
| 7 | 1.395 | 0.2 | air | asphere |
| 8 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 9 | infinity | 0.685 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1 | -1.315E-01 | 2.795E-01 | -1.884E+00 | 3.065E+00 | -2.5E+00 | 0 | 0 |
| 3 | -0.1 | -4.34E-01 | 1.093E+00 | -8.623E+00 | 2.729E+01 | -4.05E+01 | 1.9E+01 | 0 |
| 4 | 0 | -1.528E+00 | 5.591E+00 | -2.05E+01 | 5.542E+01 | -7.747E+01 | 4.288E+01 | 0 |
| 5 | -93.67 | -1.865E+00 | 6.65E+00 | -1.634E+01 | 2.848E+01 | -2.594E+01 | 9.403E+00 | 0 |
| 6 | -5.967 | -4.018E-01 | 2.293E-01 | -1.049E-01 | 3.73E-02 | -5.939E-03 | 6.771E-03 | -2.685E-03 |
| 7 | -4.152 | -2.748E-01 | 1.264E-01 | -3.001E-02 | -2.374E-02 | 1.774E-02 | -3.884E-03 | -3.969E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
