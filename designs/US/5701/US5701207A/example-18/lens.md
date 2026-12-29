# Camera lens, 3 elements, 25.59 mm, f/8

- lens: US5701207A/example-18
- source: US5701207A
- example: Example 18, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.59
- f_number: 8
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Corporation from the patent "Camera with a fixed focal length lens". It has
3 elements and 4 aspheric surfaces. The focal length is 25.59 mm at f/8, with a half field of 34.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.924 | 4.8 | 1.492 / 57 | element 1, asphere |
| 2 | 41.951 | 1.4 | air |  |
| 3 | -34.839 | 0.91 | 1.583 / 30 | element 2, asphere |
| 4 | 4.901 | 1 | air |  |
| 5 | 7.659 | 1.8 | 1.492 / 57 | element 3, asphere |
| 6 | -14.422 | 16.972536 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.265375 | 1.38363E-05 | 1.34404E-06 | -8.46045E-09 |
| 3 | -23.3716 | -4.15426E-04 | 2.54099E-05 | -5.72069E-07 |
| 5 | -9.96968 | 3.61975E-03 | -9.53691E-05 | -8.07929E-06 |
| 6 | -0.0064442 | -6.93889E-04 | 9.8659E-04 | -2.88852E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.59 | mm | 0.102 | printed | lens table of Example 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the aperture stop is behind the last surface. It does not say at what distance, so surface 6
  next to it is used.
