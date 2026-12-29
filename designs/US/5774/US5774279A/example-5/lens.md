# Camera lens, 5 elements, 4.4 mm, f/2.8

- lens: US5774279A/example-5
- source: US5774279A
- example: Example 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 2.8
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 5
elements and 3 aspheric surfaces. The focal length is 4.4 mm at f/2.8, with a half field of 40.5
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
- Half field: 40.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.74 | 1.17 | 1.492 / 57 | element 1 |
| 2 | 3.39 | 9.04 | air | asphere |
| 3 | infinity | 1 | 1.492 / 57 |  |
| 4 | infinity | 3.6 | air |  |
| 5 | 9.468 | 1.5 | 1.48749 / 70.2 | element 2 |
| 6 | -8.173 | 0.5 | air |  |
| 7 | 7.128 | 3.2 | 1.492 / 57 | element 3, asphere |
| 8 | -3.5 | 1.2 | 1.583 / 30 | element 4 |
| 9 | -41.355 | 0.5 | air | asphere |
| 10 | -10.29 | 1.2 | 1.583 / 30 | element 5 |
| 11 | -74.509 | 1 | air |  |
| 12 | infinity | 2.8 | 1.51633 / 64.1 |  |
| 13 | infinity | 1.793075 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.52344 | 3.7933E-04 | 1.9937E-04 | -5.8843E-06 | -5.2792E-07 | 8.1861E-08 |
| 7 | -3.3438 | 6.5833E-04 | 5.7156E-05 | -2.2859E-05 | 4.651E-06 | -2.8499E-07 |
| 9 | -9.0635 | -1.944E-04 | 1.0483E-04 | -2.1995E-05 | 1.8697E-06 | -4.2737E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
