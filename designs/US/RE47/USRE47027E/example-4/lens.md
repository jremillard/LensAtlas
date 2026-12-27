# Miniature camera lens, 5 elements, 3.775 mm, f/2

- lens: USRE47027E/example-4
- source: USRE47027E
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.775
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.775 mm at f/2.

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
| 1 | 2.023 | 0.61 | 1.5346 / 56.2 | element 1, asphere |
| 2 | -5.183 | 0.0845 | air | asphere |
| 3 | 4.718 | 0.29 | 1.6142 / 25.6 | element 2, asphere |
| 4 | 1.45 | 0.321 | air | asphere |
| 5 | 5.009 | 0.519 | 1.5346 / 56.2 | element 3, asphere |
| 6 | -34.447 | 0.4905 | air | asphere |
| 7 | -2.52 | 0.5424 | 1.5346 / 56.2 | element 4, asphere |
| 8 | -0.94 | 0.03 | air | asphere |
| 9 | 95 | 0.766 | 1.5346 / 56.2 | element 5, asphere |
| 10 | 1.14 | 0.5 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.421 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.39E-02 | 1.22E-02 | -2.7E-02 | 0 | 0 |
| 2 | 0 | 7.27E-02 | -6.14E-02 | 0 | 0 | 0 |
| 3 | -43.3 | -3.3E-02 | 1.068E-01 | -1.238E-01 | 3.42E-02 | 1.16E-02 |
| 4 | -1.451 | -1.69E-01 | 2.655E-01 | -1.954E-01 | 5.57E-02 | 3.393E-03 |
| 5 | -18 | -4.73E-02 | -6.79E-03 | 3.63E-02 | -5.4E-03 | 0 |
| 6 | 0 | -4.97E-02 | 2.03E-02 | -4.44E-02 | 2.46E-02 | 1.251E-03 |
| 7 | 2.12 | 1.45E-02 | 5.82E-02 | -3.1E-02 | 4.256E-03 | 2.075E-03 |
| 8 | -3.13 | -5.45E-02 | 3.4E-02 | 1.83E-02 | -9.964E-03 | 1.03E-03 |
| 9 | 0 | -6.44E-02 | 8.226E-03 | 2.074E-03 | -3.618E-04 | 0 |
| 10 | -7.25 | -6.09E-02 | 1.88E-02 | -5.456E-03 | 8.217E-04 | -5.4E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.775 | mm | 0.0151 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
