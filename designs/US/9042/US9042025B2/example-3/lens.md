# Eyepiece, 3 elements, 21 mm

- lens: US9042025B2/example-3
- source: US9042025B2
- example: Example 3, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21
- f_number: not given
- half_field_deg: 15.98
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by FUJIFILM CORPORATION from the patent "Eyepiece optical system". It has 3 elements and
2 aspheric surfaces. The focal length is 21 mm, with a half field of 15.98 degrees.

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
- Half field: 15.985 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.49023 / 57.45 |  |
| 2 | infinity | 11.2 | air |  |
| 3 | 28 | 4 | 1.49023 / 57.45 | element 1 |
| 4 | -34.9964 | 2.26 | air |  |
| 5 | -9.8 | 1.1 | 1.92286 / 18.9 | element 2 |
| 6 | -15.3855 | 0.2 | air |  |
| 7 | 59.8667 | 6.4 | 1.49023 / 57.45 | element 3, asphere |
| 8 | -11.3205 | 18.275292 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 36.2829 | -1.47012E-04 | 2.53539E-06 | -4.16017E-08 | 1.90525E-10 |
| 8 | -2.089157 | -1.622526E-04 | 1.502165E-06 | -2.207009E-08 | 9.714352E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21 | mm | 0.084 | printed | lens table of Example 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -32.3 | mm | 0.258 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints KA in a formula with 1 - KA c² h², so KA is 1 + K.
