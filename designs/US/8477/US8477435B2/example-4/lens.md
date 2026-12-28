# Miniature camera lens, 4 elements, 4.764 mm, f/2.81

- lens: US8477435B2/example-4
- source: US8477435B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.764
- f_number: 2.81
- half_field_deg: 31.08
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.764 mm at f/2.81, with a half field of 31.08 degrees.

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
- Half field: 31.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.435 | 0.65 | 1.5247 / 56.2 | element 1, asphere |
| 3 | 30.28 | 0.1 | air | asphere |
| 4 | 4.19 | 0.3 | 1.6142 / 26 | element 2, asphere |
| 5 | 1.5 | 0.7 | air | asphere |
| 6 | -13.63 | 0.45 | 1.5847 / 30 | element 3, asphere |
| 7 | -5.68 | 0.1 | air | asphere |
| 8 | 155 | 0.8 | 1.5346 / 56.3 | element 4, asphere |
| 9 | -100 | 0.2 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 1.6457 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.557264E-03 | -2.939159E-02 | 1.301751E-02 | 1.301701E-01 | -2.929961E-01 | 1.418133E-01 |
| 3 | 0 | -1.975936E-01 | 2.785038E-01 | -1.397215E-02 | -2.781911E-01 | 3.551117E-02 | 7.581697E-02 |
| 4 | 0 | -4.224099E-01 | 8.417074E-01 | -8.766306E-01 | 5.49551E-01 | -2.537399E-01 | 5.335235E-02 |
| 5 | 0 | -3.085904E-01 | 6.857857E-01 | -5.15442E-01 | -5.453786E-01 | 1.606895E+00 | -9.327949E-01 |
| 6 | 0 | -2.604538E-01 | 5.333212E-01 | -7.78092E-01 | 5.195351E-01 | -1.659964E-01 | 0 |
| 7 | 0 | -2.493735E-01 | 3.459725E-01 | -2.662888E-01 | 1.119992E-01 | -1.953619E-02 | 0 |
| 8 | 0 | -1.880089E-01 | 9.282069E-02 | -4.447643E-03 | -6.306204E-03 | 1.379567E-03 | -6.846129E-05 |
| 9 | 0 | -4.798368E-02 | -1.695288E-02 | 9.261266E-03 | -3.865081E-04 | -9.596691E-04 | 1.844111E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.764 | mm | 0.0191 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
