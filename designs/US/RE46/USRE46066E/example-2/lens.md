# Miniature camera lens, 5 elements, 3.77 mm, f/2.4

- lens: USRE46066E/example-2
- source: USRE46066E
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 2.4
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.77 mm at f/2.4, with a half field of 34.1 degrees.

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
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.493 | 0.556 | 1.5346 / 56 | element 1, stop, asphere |
| 2 | 14.784 | 0.056 | air | asphere |
| 3 | 4.729 | 0.3 | 1.6142 / 25.6 | element 2, asphere |
| 4 | 2.007 | 0.397 | air | asphere |
| 5 | 108.743 | 0.421 | 1.5346 / 56 | element 3, asphere |
| 6 | -14.924 | 0.476 | air | asphere |
| 7 | -5.091 | 0.36 | 1.5346 / 56 | element 4, asphere |
| 8 | -5.369 | 0.05 | air | asphere |
| 9 | 1.418 | 0.698 | 1.5346 / 56 | element 5, asphere |
| 10 | 1.165 | 0.23 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 12 | infinity | 0.678 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.255E-03 | -4.129E-02 | 1.132E-01 | -1.049E-01 | 0 | 0 | 0 |
| 2 | 0 | -2.825E-01 | 7.723E-01 | -9.44E-01 | 3.726E-01 | 0 | 0 | 0 |
| 3 | 0 | -3.734E-01 | 1.044E+00 | -1.323E+00 | 6.032E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.717E-01 | 5.707E-01 | -6.998E-01 | 3.844E-01 | 0 | 0 | 0 |
| 5 | 0 | -2.054E-01 | 1.713E-01 | -1.914E-01 | 1.958E-01 | -3.96E-02 | -7.774E-02 | 7.858E-02 |
| 6 | 0 | -1.524E-01 | 7.643E-02 | -2.748E-01 | 4.993E-01 | -4.129E-01 | 1.599E-01 | -1.368E-02 |
| 7 | 0 | 3.64E-01 | -4.616E-01 | 3.053E-01 | -1.136E-01 | -4.529E-03 | 1.468E-02 | -2.504E-03 |
| 8 | 0 | 7.91E-02 | 3.361E-02 | -7.125E-02 | 3.114E-02 | -7.641E-03 | 1.611E-03 | -2.105E-04 |
| 9 | -1.185 | -4.504E-01 | 2.282E-01 | -5.422E-02 | 2.221E-03 | 1.447E-03 | -1.663E-04 | -1.361E-05 |
| 10 | -3.044 | -2.102E-01 | 1.146E-01 | -4.589E-02 | 1.134E-02 | -1.666E-03 | 1.401E-04 | -6.063E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
