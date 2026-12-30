# Zoom lens, 4 elements, 39.18 mm, f/4

- lens: US5434711A/example-4
- source: US5434711A
- example: Example 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.18
- f_number: 4
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 4
elements and 5 aspheric surfaces. The focal length is 39.18 mm at f/4, with a half field of 29.5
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
- Half field: 29.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -909.905 | 1.5 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 36.538 | 2.57 | air |  |
| 3 | 19.265 | 6.42 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -63.275 | 4.02 | air |  |
| 5 | -23.95 | 7 | 1.56907 / 71.3 | element 3, asphere |
| 6 | -13.365 | 19.37 | air | asphere |
| 7 | -13.993 | 1.5 | 1.72916 / 54.7 | element 4 |
| 8 | -66.591 | 9.0302 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.07136E-05 | 6.55687E-08 | -5.89862E-11 |
| 3 | 0 | 2.06256E-05 | -1.07901E-07 | 0 |
| 5 | 0 | -1.47086E-04 | 5.09211E-07 | -4.48661E-08 |
| 6 | 0 | -4.11337E-05 | 3.37492E-07 | -9.34828E-09 |
| 8 | 0 | -2.90114E-05 | 6.78345E-08 | -2.80831E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.18 | mm | 0.157 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.03 | mm | 0.0361 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 6 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
