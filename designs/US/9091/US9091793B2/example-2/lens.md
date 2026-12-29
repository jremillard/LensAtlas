# Miniature camera lens, 3 elements, 2.44 mm, f/2.8

- lens: US9091793B2/example-2
- source: US9091793B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.44
- f_number: 2.8
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.44 mm at f/2.8, with a half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air |  |
| 2 | 1.13 | 0.468 | 1.5351 / 56.1 | element 1, asphere |
| 3 | -10.081 | 0.347 | air | asphere |
| 4 | -1.466 | 0.264 | 1.6142 / 26 | element 2, asphere |
| 5 | 2.827 | 0.262 | air | asphere |
| 6 | 0.685 | 0.669 | 1.5351 / 56.1 | element 3, asphere |
| 7 | 1.166 | 0.32 | air | asphere |
| 8 | infinity | 0.2 | 1.5163 / 64.1 |  |
| 9 | infinity | 0.429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1136 | -1.96E-01 | 4.231E-01 | -6.682E+00 | 1.496E+01 | -2.252E+01 | 0 | 0 |
| 3 | 0 | -8.476E-01 | 3.284E+00 | -3.331E+01 | 1.478E+02 | -3.363E+02 | 2.821E+02 | 0 |
| 4 | 0 | -2.665E+00 | 1.405E+01 | -7.699E+01 | 3.044E+02 | -5.98E+02 | 4.344E+02 | 0 |
| 5 | -107.4 | -3.256E+00 | 1.698E+01 | -6.174E+01 | 1.548E+02 | -2.073E+02 | 1.132E+02 | 0 |
| 6 | -5.416 | -6.065E-01 | 6.036E-01 | -4.126E-01 | 1.66E-01 | -8.236E-02 | 6.905E-02 | -2.028E-02 |
| 7 | -2.206 | -5.149E-01 | 3.978E-01 | -1.06E-01 | -1.347E-01 | 1.338E-01 | -4.72E-02 | 5.59E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.44 | mm | 0.00976 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
