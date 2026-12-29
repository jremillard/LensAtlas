# Miniature camera lens, 2 elements, 1 mm, f/3.5

- lens: US6577456B2/embodiment-2
- source: US6577456B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 34.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens". It has
2 elements and 4 aspheric surfaces. The focal length is 1 mm at f/3.5, with a half field of 34.05
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5132 | 0.3872 | 1.50848 / 56.4 | element 1, asphere |
| 2 | 0.7598 | 0.0553 | air | asphere |
| 3 | 0.8362 | 0.5809 | 1.497 / 81.6 | element 2, asphere |
| 4 | -2.2141 | 0.361927 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.5975 | -2.7993E-01 | 9.8286E-02 | 2.402E-02 | 1.2487E-03 |
| 2 | -23.2863 | 1.7026E+00 | 3.4371E-01 | 4.1703E-03 | 3.0642E-05 |
| 3 | -11.6032 | 3.3371E+00 | -3.4891E+00 | -1.3421E-02 | 1.5964E-02 |
| 4 | 11.8586 | 7.4988E-01 | -1.0254E+00 | -8.4053E-02 | -8.9622E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
