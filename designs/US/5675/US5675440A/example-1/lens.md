# Camera lens, 4 elements, 34.25 mm, f/2.89

- lens: US5675440A/example-1
- source: US5675440A
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.25
- f_number: 2.89
- half_field_deg: 32.24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens". It has 4 elements
and one aspheric surface. The focal length is 34.25 mm at f/2.89, with a half field of 32.24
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
- Half field: 32.24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.1879 | 2.68 | 1.729157 / 54.68 | element 1 |
| 2 | 34.1203 | 0.95 | air |  |
| 3 | -60.5922 | 1 | 1.761821 / 26.52 | element 2 |
| 4 | 25.7455 | 2.57 | air |  |
| 5 | 26.3702 | 5.57 | 1.62374 / 47.1 | element 3 |
| 6 | -28.5578 | 5.779 | air |  |
| 7 | -7.2886 | 1.171 | 1.52542 / 55.78 | element 4 |
| 8 | -14.0439 | 14.953065 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 7.03295E-06 | -6.81065E-07 | 5.66708E-09 | -6.13671E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.25 | mm | 0.137 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
