# Miniature camera lens, 6 elements, 5.64 mm, f/2.4

- lens: US9835825B2/example-5
- source: US9835825B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.64
- f_number: 2.4
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.64 mm at f/2.4, with a half field of 34.6 degrees.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.92 | 0.775 | 1.5346 / 56.1 | element 1, stop, asphere |
| 2 | 18.951 | 0.042 | air | asphere |
| 3 | -278.506 | 0.238 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 3.481 | 0.237 | air | asphere |
| 5 | 2.706 | 0.455 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 6.053 | 0.386 | air | asphere |
| 7 | -2.832 | 0.523 | 1.5346 / 56.1 | element 4, asphere |
| 8 | -3.718 | 0.28 | air | asphere |
| 9 | 4.395 | 1.004 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 3.026 | 0.123 | air | asphere |
| 11 | 4.096 | 0.74 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 4.658 | 0.15 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 1.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.343E-03 | 1.228E-02 | -2.152E-02 | 6.706E-03 | 3.56E-03 | -3.355E-03 | 2.569E-05 |
| 2 | 0 | 1.757E-01 | -4.966E-01 | 5.78E-01 | -3.658E-01 | 1.014E-01 | 1.928E-03 | -5.101E-03 |
| 3 | 0 | 1.698E-01 | -4.83E-01 | 6.095E-01 | -3.535E-01 | 5.194E-02 | 3.49E-02 | -1.188E-02 |
| 4 | 0 | -4.912E-04 | -9.2E-02 | 1.704E-01 | -8.597E-02 | -8.383E-03 | 2.072E-02 | -4.536E-03 |
| 5 | 0 | -4.045E-02 | -6.692E-02 | 6.874E-02 | -7.72E-02 | 4.907E-02 | -1.518E-02 | 3.25E-03 |
| 6 | 0 | 8.533E-04 | -1.424E-02 | -2.975E-02 | 1.607E-02 | -8.649E-04 | -1.295E-05 | 9.492E-04 |
| 7 | 0 | -2.304E-02 | 4.427E-02 | -2.227E-02 | 9.644E-04 | 1.563E-03 | 2.818E-03 | -1.326E-03 |
| 8 | 0 | -1.398E-01 | 1.161E-01 | -6.171E-02 | 2.276E-02 | 2.432E-05 | -2.446E-03 | 3.55E-04 |
| 9 | 0 | -1.479E-01 | 6.628E-02 | -3.565E-02 | 1.008E-02 | 7.377E-04 | -1.492E-03 | 2.857E-04 |
| 10 | 0 | -6.9E-02 | 4.109E-03 | 1.831E-04 | -1.378E-04 | 2.007E-05 | 4.261E-07 | -1.668E-07 |
| 11 | 0 | -8.716E-02 | 1.354E-02 | -9.241E-05 | -1.107E-04 | 4.442E-07 | 8.477E-07 | -3.171E-08 |
| 12 | 0 | -7.134E-02 | 1.513E-02 | -1.382E-03 | 1.076E-05 | 4.874E-06 | -4.061E-09 | -1.634E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.64 | mm | 0.0226 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
