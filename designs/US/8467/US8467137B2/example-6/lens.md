# Miniature camera lens, 5 elements, 3.735 mm, f/2.52

- lens: US8467137B2/example-6
- source: US8467137B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.735
- f_number: 2.52
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens unit". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.735 mm at f/2.52.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.695 | 0.619 | 1.535 / 56.2 | element 1, asphere |
| 2 | -5.187 | 0.025 | air | asphere |
| 3 | 28.084 | 0.29 | 1.614 / 25.6 | element 2, asphere |
| 4 | 2.032 | 0.37 | air | asphere |
| 5 | 7.899 | 0.489 | 1.535 / 56.2 | element 3, asphere |
| 6 | 7.618 | 0.332 | air | asphere |
| 7 | -7.236 | 0.613 | 1.535 / 56.2 | element 4, asphere |
| 8 | -0.902 | 0.183 | air | asphere |
| 9 | -6.707 | 0.486 | 1.535 / 56.2 | element 5, asphere |
| 10 | 1.058 | 0.4 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 0.536 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.543 | 2.455E-02 | 1.481E-02 | -6.848E-02 | 0 | 0 |
| 2 | 0 | 1.026E-01 | -3.046E-01 | 1.204E-01 | 0 | 0 |
| 3 | 0 | 3.524E-02 | -9.636E-02 | -1.443E-01 | 1.924E-01 | 0 |
| 4 | -0.5102 | -7.046E-02 | 2.384E-01 | -3.299E-01 | 2.48E-01 | -6.192E-02 |
| 5 | -34.98 | -1.198E-01 | -5.589E-03 | 1.233E-01 | -9.417E-02 | 2.174E-02 |
| 6 | 0 | -8.138E-02 | -1.02E-01 | 1.061E-01 | -5.521E-02 | 9.084E-03 |
| 7 | 0 | 4.2E-02 | -6.957E-02 | -7.079E-02 | 7.988E-02 | -2.896E-02 |
| 8 | -4.184 | -1.332E-01 | 1.594E-01 | -1.711E-01 | 8.845E-02 | -1.52E-02 |
| 9 | 0 | -1.55E-01 | 5.556E-02 | -5.441E-03 | 0 | 0 |
| 10 | -8.078 | -1.204E-01 | 6.156E-02 | -2.281E-02 | 4.969E-03 | -5.872E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7348 | mm | 0.0149 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
