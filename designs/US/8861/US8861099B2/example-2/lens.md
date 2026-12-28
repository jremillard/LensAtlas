# Miniature camera lens, 6 elements, 4.2 mm, f/2.4

- lens: US8861099B2/example-2
- source: US8861099B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.4
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.2 mm at f/2.4, with a half field of 34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.678 | 0.453 | 1.5346 / 56.2 | element 1, stop, asphere |
| 2 | 15.19 | 0.036 | air | asphere |
| 3 | 3.693 | 0.361 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 1.585 | 0.325 | air | asphere |
| 5 | 212.104 | 0.317 | 1.5438 / 55.8 | element 3, asphere |
| 6 | -3.973 | 0.53 | air | asphere |
| 7 | -2.088 | 0.63 | 1.5438 / 55.8 | element 4, asphere |
| 8 | -0.941 | 0.03 | air | asphere |
| 9 | -2.086 | 0.295 | 1.6355 / 23.9 | element 5, asphere |
| 10 | -2.654 | 0.062 | air | asphere |
| 11 | 4.257 | 0.506 | 1.5346 / 56.2 | element 6, asphere |
| 12 | 1.097 | 0.5 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.4341 | 2.636E-02 | 3.346E-02 | -5.451E-02 | 5.353E-02 |
| 2 | 0 | -3.75E-03 | 7.392E-02 | -1.196E-02 | -1.803E-02 |
| 3 | -16.02 | -6.074E-02 | 1.095E-01 | -2.518E-02 | -4.92E-02 |
| 4 | 1.269 | -1.38E-01 | 3.979E-02 | 3.077E-02 | -7.969E-02 |
| 5 | 0 | -4.841E-02 | -2.391E-02 | -7.584E-03 | 7.198E-02 |
| 6 | 2.362 | -2.634E-02 | 1.985E-02 | -5.71E-02 | 6.707E-02 |
| 7 | -2.318 | -4.166E-03 | 2.785E-03 | 5.737E-03 | -1.015E-04 |
| 8 | -1.141 | 1.305E-01 | -8.927E-02 | 4.83E-02 | -9.394E-03 |
| 9 | 0.3883 | -1.031E-02 | 2.401E-02 | -1.775E-03 | 3.107E-04 |
| 10 | 0.06565 | -6.384E-03 | 1.213E-03 | 3.863E-04 | 2.589E-04 |
| 11 | -403.1 | -3.95E-02 | 5.345E-03 | 2.809E-04 | -2.179E-05 |
| 12 | -8.583 | -4.045E-02 | 8.872E-03 | -1.129E-03 | 5.618E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
