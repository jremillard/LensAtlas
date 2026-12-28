# Miniature camera lens, 4 elements, 4.792 mm, f/2.8

- lens: US8477435B2/example-1
- source: US8477435B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.792
- f_number: 2.8
- half_field_deg: 30.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.792 mm at f/2.8, with a half field of 30.94 degrees.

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
- Half field: 30.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.42 | 0.87 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -7.22 | 0.05 | air | asphere |
| 4 | 16.15 | 0.316 | 1.6142 / 26 | element 2, asphere |
| 5 | 1.66 | 0.382 | air | asphere |
| 6 | -3.06 | 0.53 | 1.5247 / 56.2 | element 3, asphere |
| 7 | -3.11 | 0.08 | air | asphere |
| 8 | 80 | 1.489 | 1.5247 / 56.2 | element 4, asphere |
| 9 | -24 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 1.0924 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.7124138 | -3.255467E-02 | -3.345029E-02 | 6.443935E-02 | -8.410124E-02 | 0 | 0 | 0 |
| 3 | 76.5037 | 6.319932E-03 | 3.587828E-01 | -3.390403E-01 | -3.205488E-02 | 0 | 0 | 0 |
| 4 | 0 | -7.977956E-02 | 2.264327E-01 | 1.561367E-01 | -7.007116E-01 | 0 | 0 | 0 |
| 5 | -0.7378725 | -5.955688E-02 | 3.026794E-01 | -1.537807E-01 | -8.573522E-02 | 0 | 0 | 0 |
| 6 | 0 | 7.704037E-03 | 9.406414E-02 | -3.842276E-02 | -2.456153E-02 | 1.710539E-02 | 4.229176E-02 | -8.107767E-02 |
| 7 | -2.354755 | 4.800647E-02 | 3.015033E-02 | -3.352903E-03 | -4.870813E-03 | -1.8744E-03 | -3.102981E-04 | 1.104519E-04 |
| 8 | 0 | -1.928571E-02 | 7.510676E-03 | -1.975988E-03 | 4.959047E-04 | 3.811335E-04 | 1.738822E-05 | -8.256141E-05 |
| 9 | -1000 | -1.514598E-02 | -1.263258E-02 | 4.078326E-03 | -5.722523E-04 | -5.72876E-05 | 1.467244E-05 | 1.25768E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.792 | mm | 0.0192 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
