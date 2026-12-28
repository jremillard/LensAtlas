# Miniature camera lens, 5 elements, 3.58 mm, f/2.8

- lens: US9134506B2/example-2
- source: US9134506B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.58
- f_number: 2.8
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.58 mm at f/2.8, with a half field of 39.7 degrees.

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
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.281 | 0.488 | 1.544 / 55.6 | element 1, asphere |
| 3 | -6.672 | 0.073 | air | asphere |
| 4 | -2.99 | 0.291 | 1.638 / 23.3 | element 2, asphere |
| 5 | 17.871 | 0.271 | air | asphere |
| 6 | 5.699 | 0.386 | 1.535 / 56.1 | element 3, asphere |
| 7 | 5.049 | 0.364 | air | asphere |
| 8 | -3.483 | 0.306 | 1.544 / 55.6 | element 4, asphere |
| 9 | -1.112 | 0.412 | air | asphere |
| 10 | -2.455 | 0.291 | 1.525 / 56 | element 5, asphere |
| 11 | 1.089 | 0.2 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.231 | 2.812E-03 | -8.227E-02 | -2.075E-01 | -4.139E-01 | 0 | 0 | 0 |
| 3 | 0 | -1.227E-01 | -2.524E-02 | 1.581E-01 | -1.396E+00 | 9.63E-01 | 0 | 0 |
| 4 | 0 | 2.771E-01 | 2.763E-01 | -3.512E-01 | -8.447E-01 | 1.392E+00 | 0 | 0 |
| 5 | 0 | 3.381E-01 | 3.197E-01 | -4.528E-01 | 3.312E-01 | 2.13E+00 | -3.966E+00 | 0 |
| 6 | 0 | -3.148E-01 | 1.61E-01 | 7.19E-02 | -3.015E-01 | 6.246E-01 | 2.838E-01 | -1.016E+00 |
| 7 | -68.29 | -2.355E-01 | -1.315E-01 | 1.128E-01 | -6E-02 | 6.665E-02 | 6.632E-02 | -6.472E-02 |
| 8 | 6.331 | 5.988E-02 | -1.231E-01 | -8.573E-02 | 2.828E-02 | -3.535E-02 | 2.409E-02 | 0 |
| 9 | -5.107 | 2.077E-03 | 1.526E-01 | -1.807E-01 | 8.401E-02 | -1.256E-02 | -7.228E-04 | 0 |
| 10 | 0 | -1.99E-01 | 8.047E-02 | 1.38E-03 | 1.831E-04 | -4.237E-04 | -1.611E-04 | 0 |
| 11 | -10.19 | -1.77E-01 | 8.804E-02 | -3.015E-02 | 4.743E-03 | -2.921E-04 | 4.119E-05 | -1.27E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.58 | mm | 0.0143 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.7 deg | 2.96 | mm | 0.0592 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
