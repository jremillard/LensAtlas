# Camera lens, 11 elements, 21.072 mm, f/1.5

- lens: US5920433A/example-3
- source: US5920433A
- example: Example 3, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.072
- f_number: 1.5
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Large relative aperture telecentric lens".
It has 11 elements and 2 aspheric surfaces. The focal length is 21.072 mm at f/1.5, with a half
field of 40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.173 | 4 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 48.315 | 13.78 | air |  |
| 3 | 67.457 | 3.2 | 1.51633 / 64.1 | element 2 |
| 4 | 25.536 | 8.28 | air |  |
| 5 | 27.833 | 3 | 1.51633 / 64.1 | element 3 |
| 6 | 20.494 | 15.9 | air |  |
| 7 | -133.512 | 1.8 | 1.51633 / 64.1 | element 4 |
| 8 | 133.509 | 1.26 | air |  |
| 9 | 42.447 | 5.85 | 1.84666 / 23.8 | element 5 |
| 10 | -209.136 | 7.5 | air |  |
| 11 | -66.939 | 3.7 | 1.834 / 37.2 | element 6 |
| 12 | -37.683 | 7.91 | air |  |
| 13 | -25.087 | 2.2 | 1.84666 / 23.8 | element 7 |
| 14 | 34.968 | 14.3 | 1.6968 / 55.5 | element 8 |
| 15 | -34.971 | 6.84 | air |  |
| 16 | 54.229 | 15.8 | 1.60311 / 60.6 | element 9 |
| 17 | -102.193 | 9.64 | air |  |
| 18 | 67.149 | 13.5 | 1.49171 / 57.4 | element 10, asphere |
| 19 | -54.806 | 3.53 | air |  |
| 20 | -38.859 | 3.2 | 1.51633 / 64.1 | element 11 |
| 21 | -82.721 | 0.2 | air |  |
| 22 | infinity | 4.9 | 1.49 / 58.6 |  |
| 23 | infinity | 16.254501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.07228 | 2.43265E-06 | -7.6832E-10 | 3.22413E-13 | -4.37802E-17 |
| 18 | -1.889069 | -4.1711E-06 | 5.93365E-10 | -2.9039E-12 | 2.55634E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.07193 | mm | 0.0843 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
