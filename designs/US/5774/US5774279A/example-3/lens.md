# Camera lens, 4 elements, 3.8 mm, f/2.8

- lens: US5774279A/example-3
- source: US5774279A
- example: Example 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.8
- half_field_deg: 44.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 4
elements and 3 aspheric surfaces. The focal length is 3.8 mm at f/2.8, with a half field of 44.5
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
- Half field: 44.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.563 | 1.17 | 1.492 / 57 | element 1 |
| 2 | 3.343 | 10.86 | air | asphere |
| 3 | infinity | 1 | 1.492 / 57 |  |
| 4 | infinity | 3.6 | air |  |
| 5 | 15.085 | 1.5 | 1.72916 / 54.7 | element 2 |
| 6 | -11.553 | 1 | air |  |
| 7 | 9.247 | 3 | 1.492 / 57 | element 3, asphere |
| 8 | -3.2 | 1.2 | 1.583 / 30 | element 4 |
| 9 | 66.208 | 1 | air | asphere |
| 10 | infinity | 2.8 | 1.51633 / 64.1 |  |
| 11 | infinity | 3.86852 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.49333 | -4.4769E-04 | 2.408E-04 | -3.9695E-06 | -1.0249E-06 | 8.5239E-08 |
| 7 | -3.3478 | 4.3552E-04 | -4.0643E-05 | 1.2147E-05 | -1.1113E-06 | 1.1718E-07 |
| 9 | -9.0636 | -8.8747E-04 | 9.9794E-05 | -3.3162E-05 | 5.035E-06 | -2.6375E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
