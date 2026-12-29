# Miniature camera lens, 2 elements, 1 mm, f/2.8

- lens: US6577456B2/embodiment-1
- source: US6577456B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 34.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens". It has
2 elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.8, with a half field of 34.05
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
| 1 | -5.3259 | 0.4435 | 1.50848 / 56.4 | element 1, asphere |
| 2 | -1.3312 | 0.0554 | air | asphere |
| 3 | 1.6634 | 0.6652 | 1.497 / 81.6 | element 2, asphere |
| 4 | -0.9247 | 0.745218 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 96.8956 | -3.3733E-01 | -1.2932E-01 | -2.8489E-03 | -2.7015E-05 |
| 2 | -4.6141 | 1.7345E-02 | 3.3518E-02 | -3.3321E-04 | -2.9017E-06 |
| 3 | -8.5135 | 1.3855E+00 | -3.3064E+00 | -1.2091E-02 | 1.5668E-02 |
| 4 | -1.9131 | 9.9056E-01 | -2.327E-01 | -1.473E-01 | -1.1103E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
