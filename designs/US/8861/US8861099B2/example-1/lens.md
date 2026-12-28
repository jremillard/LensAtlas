# Miniature camera lens, 6 elements, 3.66 mm, f/2.2

- lens: US8861099B2/example-1
- source: US8861099B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.66 mm at f/2.2, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.664 | 0.49 | 1.5346 / 56.2 | element 1, stop, asphere |
| 2 | 55.973 | 0.01 | air | asphere |
| 3 | 2.584 | 0.256 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 1.736 | 0.357 | air | asphere |
| 5 | -6.143 | 0.557 | 1.5438 / 55.8 | element 3, asphere |
| 6 | -3.031 | 0.31 | air | asphere |
| 7 | -3.571 | 0.603 | 1.5438 / 55.8 | element 4, asphere |
| 8 | -1.087 | 0.048 | air | asphere |
| 9 | -2.172 | 0.297 | 1.6355 / 23.9 | element 5, asphere |
| 10 | -4.137 | 0.051 | air | asphere |
| 11 | 5.706 | 0.483 | 1.5346 / 56.2 | element 6, asphere |
| 12 | 1.014 | 0.4 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.374 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3931 | 2.248E-02 | 2.869E-03 | 2.071E-03 | -7.364E-03 |
| 2 | 0 | -1.757E-02 | 5.509E-02 | -2.15E-02 | -5.117E-02 |
| 3 | -7.847 | -5.725E-02 | 1.1E-01 | -3.55E-02 | -6.239E-02 |
| 4 | 1.488 | -1.248E-01 | 4.036E-02 | 4.55E-02 | -5.377E-02 |
| 5 | 0 | -5.07E-02 | -2.739E-02 | 1.624E-02 | 9.241E-02 |
| 6 | 0.9587 | -3.945E-02 | 2.979E-02 | -5.416E-02 | 5.463E-02 |
| 7 | 1.318 | -1.363E-02 | 4.633E-03 | -4.068E-04 | -1.838E-03 |
| 8 | -1.174 | 1.264E-01 | -9.436E-02 | 4.639E-02 | -8.842E-03 |
| 9 | 0.4381 | -4.305E-02 | 1.826E-02 | -7.458E-04 | -1.245E-03 |
| 10 | -2.53 | -2.632E-03 | -1.464E-03 | -1.408E-04 | 2.518E-04 |
| 11 | -449 | -4.139E-02 | 6.768E-03 | 2.909E-04 | -7.624E-05 |
| 12 | -6.909 | -4.366E-02 | 7.908E-03 | -1.354E-03 | 7.761E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
