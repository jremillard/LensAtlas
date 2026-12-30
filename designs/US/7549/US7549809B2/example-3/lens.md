# Miniature camera lens, 4 elements, 5.8 mm, f/2.8

- lens: US7549809B2/example-3
- source: US7549809B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image-taking lens system and
digital apparatus using the same". It has 4 elements and 6 aspheric surfaces. The focal length is
5.8 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 8.763 | 2.275 | 1.58913 / 61.25 | element 1, asphere |
| 3 | -2.86 | 0.841 | air | asphere |
| 4 | -1.618 | 0.707 | 1.5834 / 30.23 | element 2, asphere |
| 5 | -25.487 | 1.804 | 1.53048 / 55.72 | element 3 |
| 6 | -2.436 | 0.255 | air | asphere |
| 7 | 2.357 | 1.045 | 1.53048 / 55.72 | element 4, asphere |
| 8 | 1.842 | 1 | air | asphere |
| 9 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 10 | infinity | 1.210179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 3.4022 | -8.4994E-03 | -1.7163E-03 | -4.5142E-04 | 0 | 0 |
| 3 | 0.5181 | 1.325E-03 | -6.4911E-04 | 2.457E-04 | 0 | 0 |
| 4 | -0.45708 | 3.2817E-02 | -2.0504E-03 | 1.3072E-03 | 0 | 0 |
| 6 | -2.9517 | -1.682E-02 | 4.482E-03 | -5.7865E-04 | 4.955E-05 | -1.8579E-06 |
| 7 | -1.52469 | -2.0378E-02 | 1.2498E-03 | -6.0592E-05 | 5.8964E-06 | -7.7882E-07 |
| 8 | -2 | -2.0906E-02 | 1.7224E-03 | -8.2559E-05 | -8.0884E-07 | 8.186E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
