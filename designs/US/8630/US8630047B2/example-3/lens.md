# Miniature camera lens, 3 elements, 2.77 mm, f/2.2

- lens: US8630047B2/example-3
- source: US8630047B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.77
- f_number: 2.2
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.77 mm at f/2.2, with a half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop |
| 2 | 1.037 | 0.442 | 1.5251 / 56 | element 1, asphere |
| 3 | 3.286 | 0.476 | air | asphere |
| 4 | -3.453 | 0.289 | 1.6142 / 26 | element 2, asphere |
| 5 | 15.602 | 0.292 | air | asphere |
| 6 | 1.254 | 0.715 | 1.5251 / 56 | element 3, asphere |
| 7 | 1.814 | 0.1 | air | asphere |
| 8 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 9 | infinity | 0.674 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.303E-02 | -2.305E-01 | 7.87E-01 | -1.13E+00 | 0 | 0 | 0 |
| 3 | 0 | 3.875E-03 | -3.473E-01 | 1.11E+00 | -2.743E+00 | 2.235E+00 | -2.792E+00 | 0 |
| 4 | 0 | -7.244E-01 | -2.783E-01 | 1.432E+01 | -7.697E+01 | 1.702E+02 | -1.336E+02 | -1.781E+01 |
| 5 | 0 | -1.237E+00 | 2.916E+00 | -3.664E+00 | -9.759E-01 | 9.582E+00 | -7.084E+00 | 2.008E-01 |
| 6 | -10.68 | -3.921E-01 | 1.058E-01 | -6.539E-02 | 1.254E-04 | 2.452E-03 | 9.836E-03 | 1.846E-02 |
| 7 | 0 | -3.132E-01 | 6.928E-02 | 1.309E-02 | -3.238E-02 | -4.128E-04 | 1.087E-02 | -3.547E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.77 | mm | 0.0111 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
