# Zoom lens, 2 elements, 32.804 mm, f/6.4

- lens: US5835281A/table-i
- source: US5835281A
- example: Table I, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.804
- f_number: 6.4
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Simplified zoom lens". It has 2
elements and 2 aspheric surfaces. The focal length is 32.804 mm at f/6.4, with a half field of 33.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.3662 | 3.5 | 1.49023 / 57.6 | element 1, asphere |
| 2 | -5.9102 | 18.05 | air | asphere |
| 3 | -18.1506 | 2.125 | 1.53522 / 40.6 | element 2 |
| 4 | -171.8729 | 11.341648 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.8614 | -3.4437E-04 | 8.0329E-10 | 1E-18 | 4.4926E-20 |
| 2 | 0.4616 | 5.0877E-05 | -2.6558E-09 | -2.2455E-15 | 6.2577E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.804 | mm | 0.131 | printed | lens table of Table I in text.md |
| bf | paraxial focus from the last surface of the table |  | 11.324 | mm | 0.0453 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
