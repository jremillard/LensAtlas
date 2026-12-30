# Eyepiece, 3 elements, 20.8 mm

- lens: US9042025B2/example-1
- source: US9042025B2
- example: Example 1, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.8
- f_number: not given
- half_field_deg: 16.36
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by FUJIFILM CORPORATION from the patent "Eyepiece optical system". It has 3 elements and
2 aspheric surfaces. The focal length is 20.8 mm, with a half field of 16.36 degrees.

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
- Half field: 16.36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.5168 / 64.2 |  |
| 2 | infinity | 11.21 | air |  |
| 3 | infinity | 3 | 1.713 / 53.94 | element 1 |
| 4 | -22.5376 | 2.11 | air |  |
| 5 | -9.2 | 1.1 | 1.92286 / 18.9 | element 2 |
| 6 | -14.9124 | 0.2 | air |  |
| 7 | 70.9614 | 6.5 | 1.49023 / 57.45 | element 3, asphere |
| 8 | -10.7119 | 19.731007 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 56.6439 | -5.62831E-05 | 6.75349E-07 | -1.50339E-08 | 2.87531E-11 | 0 | 0 |
| 8 | -3.11333 | -2.43312E-04 | 1.68224E-06 | -1.56038E-08 | 6.40509E-11 | -3.21126E-13 | 1.33351E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.8 | mm | 0.0832 | printed | lens table of Example 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -28.67 | mm | 0.229 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints KA in a formula with 1 - KA c² h², so KA is 1 + K.
