# Miniature camera lens, 4 elements, 4.747 mm, f/2.8

- lens: US8477434B2/example-1
- source: US8477434B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.747
- f_number: 2.8
- half_field_deg: 31.17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.747 mm at f/2.8, with a half field of 31.17 degrees.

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
- Half field: 31.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.975 | 0.83 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -3.2 | 0.08 | air | asphere |
| 4 | 234 | 0.283 | 1.585 / 29 | element 2, asphere |
| 5 | 1.8 | 1.27 | air | asphere |
| 6 | -2.64 | 0.46 | 1.585 / 29 | element 3, asphere |
| 7 | -2.7 | 0.01 | air | asphere |
| 8 | 0.96 | 0.45 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 0.878 | 0.7 | air | asphere |
| 10 | infinity | 0.303 | 1.51633 / 64.12 |  |
| 11 | infinity | 0.976 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.535051 | -3.584795E-02 | -5.341548E-02 | 2.682726E-02 | -4.659743E-02 | 0 | 0 | 0 |
| 3 | -31.02858 | -7.981545E-02 | -3.753298E-02 | 7.692056E-02 | -5.998601E-02 | 0 | 0 | 0 |
| 4 | -9972116000000000000000000000000000000000 | -6.158896E-02 | -1.921885E-02 | 1.090468E-01 | -1.855461E-02 | -4.523068E-02 | 5.157794E-03 | 0 |
| 5 | -7.153989 | 4.468395E-02 | 1.234487E-02 | 2.65802E-02 | -7.028294E-02 | 1.641493E-01 | -1.126544E-01 | 0 |
| 6 | -65.58193 | 6.384066E-02 | -5.601949E-02 | -1.598106E-03 | -1.21843E-03 | 9.26279E-05 | 2.751785E-03 | -1.141513E-03 |
| 7 | 0.6705719 | 9.609024E-02 | -3.575929E-02 | -1.039675E-02 | 2.55604E-03 | 1.189165E-03 | 1.056894E-04 | -1.310586E-04 |
| 8 | -3.914012 | -8.747931E-02 | 2.20924E-03 | 3.555385E-03 | -1.015133E-04 | -4.368905E-05 | -1.325858E-05 | 2.258366E-06 |
| 9 | -2.979016 | -1.045592E-01 | 2.58363E-02 | -3.520973E-03 | 5.731589E-06 | 4.469465E-05 | -1.530316E-06 | -1.856164E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.747 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
