# Zoom lens, 4 elements, 39.18 mm, f/4

- lens: US5434711A/example-5
- source: US5434711A
- example: Example 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.18
- f_number: 4
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 4
elements and 6 aspheric surfaces. The focal length is 39.18 mm at f/4, with a half field of 29.2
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
- Half field: 29.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -85.249 | 1.5 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 83.053 | 0.75 | air | asphere |
| 3 | 15.237 | 4.62 | 1.48749 / 70.2 | element 2 |
| 4 | -2524.754 | 4.02 | air |  |
| 5 | -16.153 | 6.4 | 1.56907 / 71.3 | element 3, asphere |
| 6 | -9.702 | 13.85 | air | asphere |
| 7 | -11.909 | 1.5 | 1.72916 / 54.7 | element 4, asphere |
| 8 | -55.343 | 12.867893 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.37615E-06 | -5.77215E-08 | 1.00246E-09 |
| 2 | 0 | 1.06053E-05 | -8.82891E-08 | 1.51502E-09 |
| 5 | 0 | -2.64782E-04 | -2.2831E-06 | -2.0533E-08 |
| 6 | 0 | -9.85591E-06 | 1.40264E-07 | 1.13491E-08 |
| 7 | 0 | 8.35198E-05 | 8.6179E-07 | -6.86891E-09 |
| 8 | 0 | 2.1277E-05 | -5.59959E-08 | -7.65894E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.18 | mm | 0.157 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 12.86 | mm | 0.0514 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
