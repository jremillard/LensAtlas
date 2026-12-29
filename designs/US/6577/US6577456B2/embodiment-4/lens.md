# Miniature camera lens, 2 elements, 1 mm, f/3.5

- lens: US6577456B2/embodiment-4
- source: US6577456B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens". It has
2 elements and 3 aspheric surfaces. The focal length is 1 mm at f/3.5, with a half field of 32.5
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
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4128 | 1.50848 / 56.4 | element 1 |
| 2 | -1.4743 | 0.059 | air | asphere |
| 3 | 1.273 | 0.6192 | 1.497 / 81.6 | element 2, asphere |
| 4 | -1.2375 | 0.678805 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -29.3606 | 2.2804E+00 | 1.3945E-01 | 1.4319E-03 | 7.8643E-06 |
| 3 | -1.8032 | 5.1804E+00 | -2.4554E+00 | -8.0144E-03 | 8.9842E-03 |
| 4 | -1.5426 | 2.4854E+00 | 2.8576E-02 | -8.8632E-02 | -6.167E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
