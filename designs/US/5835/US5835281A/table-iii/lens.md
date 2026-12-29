# Zoom lens, 2 elements, 31.999 mm, f/6.4

- lens: US5835281A/table-iii
- source: US5835281A
- example: Table III, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.999
- f_number: 6.4
- half_field_deg: 34.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Simplified zoom lens". It has 2
elements and 2 aspheric surfaces. The focal length is 31.999 mm at f/6.4, with a half field of 34.05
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
- Half field: 34.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.986 | 5 | 1.49023 / 57.6 | element 1, asphere |
| 2 | -7.0713 | 19.211 | air | asphere |
| 3 | -19.051 | 2.125 | 1.53522 / 40.6 | element 2 |
| 4 | -216.2229 | 9.892907 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.9701 | -3.3939E-04 | 2.6398E-05 | -1.162E-05 | 7.9416E-07 |
| 2 | 0.6652 | 1.7389E-04 | 1.4162E-06 | -2.2455E-15 | 1.2614E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.999 | mm | 0.128 | printed | lens table of Table III in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.898 | mm | 0.0396 | printed | lens table of Table III in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 2 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
