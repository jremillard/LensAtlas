# Miniature camera lens, 5 elements, 3.812 mm, f/2.65

- lens: US8467137B2/example-4
- source: US8467137B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.812
- f_number: 2.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens unit". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.812 mm at f/2.65.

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
| 1 | 1.713 | 0.605 | 1.535 / 56.2 | element 1, asphere |
| 2 | -5.188 | 0.025 | air | asphere |
| 3 | 11.629 | 0.29 | 1.614 / 25.6 | element 2, asphere |
| 4 | 1.868 | 0.35 | air | asphere |
| 5 | 8.068 | 0.45 | 1.535 / 56.2 | element 3, asphere |
| 6 | 7.62 | 0.35 | air | asphere |
| 7 | -7.166 | 0.7 | 1.535 / 56.2 | element 4, asphere |
| 8 | -0.902 | 0.17 | air | asphere |
| 9 | -6.939 | 0.47 | 1.535 / 56.2 | element 5, asphere |
| 10 | 1.049 | 0.43 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 0.553 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.112 | 3.636E-02 | -1.523E-02 | -4.869E-02 | 0 | 0 |
| 2 | 0 | 6.175E-02 | -1.849E-01 | 5.116E-02 | 0 | 0 |
| 3 | 0 | -7.981E-03 | 7.358E-02 | -2.527E-01 | 1.908E-01 | 0 |
| 4 | -0.5326 | -9.71E-02 | 3.39E-01 | -4.272E-01 | 2.613E-01 | -5.235E-02 |
| 5 | -0.8897 | -1.475E-01 | 5.695E-02 | 1.107E-01 | -8.72E-02 | 8.678E-03 |
| 6 | 0 | -1.327E-01 | 7.183E-03 | 2.671E-02 | -1.9E-03 | -2.762E-03 |
| 7 | 0 | -3.088E-02 | -1.489E-02 | -7.802E-02 | 7.15E-02 | -2.059E-02 |
| 8 | -4.031 | -1.308E-01 | 1.423E-01 | -1.448E-01 | 7.419E-02 | -1.303E-02 |
| 9 | 0 | -1.129E-01 | 3.835E-02 | -3.609E-03 | 0 | 0 |
| 10 | -7.506 | -1.076E-01 | 5.139E-02 | -1.854E-02 | 3.991E-03 | -4.714E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.812 | mm | 0.0152 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
