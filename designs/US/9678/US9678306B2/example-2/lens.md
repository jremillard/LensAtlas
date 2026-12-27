# Miniature camera lens, 5 elements, 2.72 mm, f/2.2

- lens: US9678306B2/example-2
- source: US9678306B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.72
- f_number: 2.2
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 2.72 mm at f/2.2, with a
half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.144 | air | stop |
| 2 | 1.211 | 0.384 | 1.544 / 55.57 | element 1, asphere |
| 3 | 10.995 | 0.065 | air | asphere |
| 4 | 9.551 | 0.19 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.828 | 0.153 | air | asphere |
| 6 | 1.865 | 0.265 | 1.535 / 56.16 | element 3, asphere |
| 7 | 4.067 | 0.385 | air | asphere |
| 8 | -1.91 | 0.352 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.7 | 0.015 | air | asphere |
| 10 | infinity | 0.2 | 1.535 / 56.16 | asphere |
| 11 | infinity | 0.099 | air | asphere |
| 12 | 29.76 | 0.234 | 1.535 / 56.16 | element 5, asphere |
| 13 | 0.809 | 0.25 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.3125 | -6.889E-02 | 8.558E-02 | -7.591E-01 | 9.274E-01 | -1.026E-01 | -2.958E+00 |
| 3 | 0 | -3.482E-01 | 1.907E+00 | -8.068E+00 | 1.794E+01 | -2.571E+01 | 1.694E+01 |
| 4 | 0 | -5.452E-01 | 3.581E+00 | -1.233E+01 | 2.486E+01 | -3.208E+01 | 2.178E+01 |
| 5 | -22.03 | -6.307E-02 | 1.661E+00 | -4.071E+00 | 6.064E+00 | -7.226E+00 | 5.551E+00 |
| 6 | 0 | -4.443E-01 | 4.862E-01 | -5.386E-01 | 1.267E+00 | -1.021E+00 | 0 |
| 7 | 0 | -1.37E-01 | -1.155E-01 | -2.717E-01 | 6.931E-01 | 0 | 0 |
| 8 | 0 | 2.417E-01 | -9.087E-02 | -1.087E-01 | -1.457E-01 | 9.019E-02 | 0 |
| 9 | -3.648 | -1.116E-01 | 3.334E-01 | -1.978E-01 | 8.103E-02 | -5.739E-02 | 1.533E-02 |
| 10 | 0 | -1.337E-01 | -9.032E-03 | 1.694E-02 | 0 | 0 | 0 |
| 11 | 0 | -2.895E-02 | -1.506E-02 | 2.224E-03 | -1.947E-04 | 0 | 0 |
| 12 | 0 | -1.946E-01 | 6.05E-02 | 2.015E-02 | -1.493E-02 | 3.095E-03 | -2.22E-04 |
| 13 | -7.338 | -2.089E-01 | 1.172E-01 | -5.833E-02 | 1.557E-02 | -2.053E-03 | 1.364E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.72 | mm | 0.0109 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.27 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.959432). The patent means something else, or the number was misread.
