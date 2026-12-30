# Eyepiece, 3 elements, 20.795 mm

- lens: US9042025B2/example-4
- source: US9042025B2
- example: Example 4, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.795
- f_number: not given
- half_field_deg: 16.26
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by FUJIFILM CORPORATION from the patent "Eyepiece optical system". It has 3 elements and
2 aspheric surfaces. The focal length is 20.795 mm, with a half field of 16.26 degrees.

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
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 16.26 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.49023 / 57.45 |  |
| 2 | infinity | 11.74 | air |  |
| 3 | 32.0687 | 3.2 | 1.62299 / 58.16 | element 1 |
| 4 | -32.0687 | 2.34 | air |  |
| 5 | -9.5518 | 0.9 | 1.84666 / 23.78 | element 2 |
| 6 | -17.99 | 0.1 | air |  |
| 7 | 120 | 6.4 | 1.49023 / 57.45 | element 3, asphere |
| 8 | -10.1533 | 17.965886 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 148.776 | -2.05036E-04 | 5.62196E-06 | -7.13615E-08 | 3.5322E-10 |
| 8 | -0.398146 | -6.70055E-05 | 3.36407E-06 | -4.23733E-08 | 2.34321E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.79459 | mm | 0.0832 | printed | lens table of Example 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -25.289 | mm | 0.202 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints KA in a formula with 1 - KA c² h², so KA is 1 + K.
