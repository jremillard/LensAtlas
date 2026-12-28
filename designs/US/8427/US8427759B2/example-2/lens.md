# Miniature camera lens, 3 elements, 2.845 mm, f/2.9

- lens: US8427759B2/example-2
- source: US8427759B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.845
- f_number: 2.9
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.845 mm at f/2.9, with a half field of 31.6 degrees.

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
- Half field: 31.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 0.9 | 0.43 | 1.5247 / 56.2 | element 1, asphere |
| 3 | 4.74 | 0.185 | air | asphere |
| 4 | -1.78 | 0.32 | 1.6142 / 26 | element 2, asphere |
| 5 | 15.96 | 0.43 | air | asphere |
| 6 | 1.3 | 0.67 | 1.5247 / 56.2 | element 3, asphere |
| 7 | 2.13 | 0.35 | air | asphere |
| 8 | infinity | 0.3 | 1.51633 / 64.2 |  |
| 9 | infinity | 0.6208 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.013885 | -1.331635E-01 | 7.683254E-02 | -1.386429E+00 | 0 | 0 | 0 | 0 |
| 3 | 0 | -9.391646E-02 | 1.435346E+00 | -3.848211E+00 | 0 | 0 | 0 | 0 |
| 4 | 1.896196 | -5.575749E-01 | 3.882751E+00 | -1.57724E+01 | 4.975935E+01 | -1.26872E+02 | 0 | 0 |
| 5 | 0 | -5.792134E-01 | 3.832462E+00 | -1.006235E+01 | 1.788974E+01 | -1.464777E+01 | 0 | 0 |
| 6 | -0.2812535 | -4.68772E-01 | 2.145791E-01 | 5.335429E-03 | -5.10389E-02 | -1.924959E-02 | 1.989603E-02 | -2.036795E-03 |
| 7 | 0 | -2.036252E-01 | 3.404486E-03 | 1.593126E-02 | 1.467323E-03 | -4.172784E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.845 | mm | 0.0114 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
