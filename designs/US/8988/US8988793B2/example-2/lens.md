# Miniature camera lens, 5 elements, 3.976 mm, f/2.42

- lens: US8988793B2/example-2
- source: US8988793B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.976
- f_number: 2.42
- half_field_deg: 32.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.976 mm at f/2.42, with a half field of 32.16 degrees.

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
- Half field: 32.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.558 | 0.6 | 1.5346 / 56 | element 1, stop, asphere |
| 2 | -12.051 | 0.068 | air | asphere |
| 3 | 9.638 | 0.32 | 1.6142 / 26 | element 2, asphere |
| 4 | 1.629 | 0.25 | air | asphere |
| 5 | 3.657 | 0.597 | 1.5346 / 56 | element 3, asphere |
| 6 | 7.759 | 0.43 | air | asphere |
| 7 | -17.253 | 0.363 | 1.6142 / 26 | element 4, asphere |
| 8 | -18.743 | 0.123 | air | asphere |
| 9 | 1.475 | 0.707 | 1.5346 / 56 | element 5, asphere |
| 10 | 1.218 | 0.235 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.12 |  |
| 12 | infinity | 0.689 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.436E-04 | -1.697E-03 | 3.632E-02 | -4.223E-02 | 0 | 0 | 0 |
| 2 | 0 | 5.202E-02 | 1.418E-01 | -3.879E-01 | 2.062E-01 | 0 | 0 | 0 |
| 3 | 0 | -3.663E-02 | 2.84E-01 | -6.571E-01 | 3.96E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.159E-01 | 3.142E-01 | -4.591E-01 | 2.641E-01 | 0 | 0 | 0 |
| 5 | 0 | -1.049E-01 | 1.795E-01 | -1.117E-01 | 2.213E-02 | 0 | 0 | 0 |
| 6 | 0 | -1.107E-01 | 1.462E-01 | -2.267E-01 | 2.435E-01 | -1.238E-01 | 2.546E-02 | -1.262E-03 |
| 7 | 0 | 1.915E-01 | -2.62E-01 | 1.558E-01 | -5.362E-02 | -1.039E-02 | 1.172E-02 | -1.809E-03 |
| 8 | 0 | 6.708E-03 | 3.015E-02 | -4.305E-02 | 1.452E-02 | -3.583E-03 | 1.332E-03 | -2.117E-04 |
| 9 | -4.937 | -3.147E-01 | 1.677E-01 | -4.332E-02 | 1.805E-03 | 8.019E-04 | 1.304E-04 | -4.485E-05 |
| 10 | -4.122 | -1.684E-01 | 8.59E-02 | -3.445E-02 | 9.084E-03 | -1.696E-03 | 2.153E-04 | -1.435E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.976 | mm | 0.0159 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
