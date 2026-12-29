# Projection lens, 5 elements, 42.9 mm, f/8

- lens: US5134522A/example-4
- source: US5134522A
- example: Example 4, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 42.9
- f_number: 8
- half_field_deg: 14.8
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Minolta Camera Co., Ltd. from the patent "Projection lens system". It has 5
elements and one aspheric surface. The focal length is 42.9 mm at f/8, with a half field of 14.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.44 | 2.2 | 1.4875 / 70.4 | element 1 |
| 2 | -22.16 | 1 | 1.8075 / 35.4 | element 2 |
| 3 | 33.24 | 5.5 | air |  |
| 4 | 87.66 | 1.5 | 1.6734 / 29.3 | element 3 |
| 5 | -29.45 | 1.5 | air |  |
| 6 | -4.96 | 0.7 | 1.6405 / 60.1 | element 4 |
| 7 | -10.7 | 10.4 | air |  |
| 8 | -9.59 | 2 | 1.6968 / 56.5 | element 5, asphere |
| 9 | -11.19 | 9.2 | air |  |
| 10 | infinity | 3 | 1.5168 / 64.2 |  |
| 11 | infinity | -2.447661 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 4.9687E-05 | 8.1212E-08 | 1.7589E-08 | -2.4237E-10 | 2.1312E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 42.9 | mm | 0.172 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: d0 = 0.0 in the table is read as the distance from the diaphragm to surface 1. The text says
  that it is near the front of the first group.
- This lens projects a film which lies on the glass plate at the end. For an object at infinity the
  image falls inside the plate, for a screen at a real distance it falls on the film. The patent
  prints no magnification.
