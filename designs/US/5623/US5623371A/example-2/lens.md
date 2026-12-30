# Camera lens, 9 elements, 50 mm, f/2.8

- lens: US5623371A/example-2
- source: US5623371A
- example: Example 2, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 2.8
- half_field_deg: 23.7
- magnification: -0.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Macro lens system". It has 9 elements
and one aspheric surface. The focal length is 50 mm at f/2.8, with a half field of 23.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.705 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.7064 | 1.7 | 1.8061 / 40.95 | element 1 |
| 2 | 26.2445 | 2.327 | air |  |
| 3 | 25.8586 | 5.5 | 1.81554 / 44.36 | element 2 |
| 4 | -142.165 | 1.6251 | air |  |
| 5 | 29.346 | 1.92 | 1.83481 / 42.72 | element 3 |
| 6 | 35.8017 | 1.592 | air |  |
| 7 | -66.5874 | 2.968 | 1.58144 / 40.77 | element 4 |
| 8 | 30.5368 | 2 | air |  |
| 9 | infinity | 5.276 | air | stop |
| 10 | -16.9524 | 1.15 | 1.69895 / 30.12 | element 5 |
| 11 | 64.7026 | 3.273 | 1.7725 / 49.6 | element 6 |
| 12 | -33.5334 | 0.14 | air | asphere |
| 13 | -546.6155 | 3.677 | 1.83481 / 42.72 | element 7 |
| 14 | -24.8379 | 2.3976 | air |  |
| 15 | -622.9217 | 4.8 | 1.51009 / 63.63 | element 8 |
| 16 | -25.9229 | 0.929 | air |  |
| 17 | -25.4089 | 1.15 | 1.6228 / 57.06 | element 9 |
| 18 | -113.0229 | 38.503577 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 9.647E-06 | 4.9878E-08 | -5.3776E-10 | 3.2522E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also prints the spaces for close objects: d4 1.467 and 0.4, d8 1.292 and 2, d14 7.7494
  and 55.0738 at the magnifications -0.10 and -1.00.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 8, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
