# Camera lens, 9 elements, 1 mm, f/3.5

- lens: US4196968A/example-1
- source: US4196968A
- example: Example 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens system".
It has 9 elements and one aspheric surface. The focal length is 1 mm at f/3.5, with a half field of
42 degrees.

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
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6088 | 0.1464 | 1.58913 / 61.1 | element 1 |
| 2 | 8.3383 | 0.0041 | air |  |
| 3 | 2.083 | 0.0488 | 1.79952 / 42.2 | element 2, asphere |
| 4 | 0.6508 | 0.3091 | air |  |
| 5 | 13.9462 | 0.0529 | 1.6779 / 50.7 | element 3 |
| 6 | 1.3168 | 0.1952 | air |  |
| 7 | 1.0677 | 0.1114 | 1.80518 / 25.4 | element 4 |
| 8 | 1.9415 | 0.648 | air |  |
| 9 | 1.749 | 0.2916 | 1.8061 / 40.9 | element 5 |
| 10 | -6.6348 | 0.0907 | air |  |
| 11 | 0.82 | 0.1041 | 1.8061 / 40.9 | element 6 |
| 12 | 2.6537 | 0.0936 | air |  |
| 13 | -2.3505 | 0.1594 | 1.84666 / 23.9 | element 7 |
| 14 | 0.8293 | 0.0732 | air |  |
| 15 | -8.5416 | 0.0915 | 1.51633 / 64.1 | element 8 |
| 16 | -0.9506 | 0.0041 | air |  |
| 17 | 14.447 | 0.0944 | 1.51633 / 64.1 | element 9 |
| 18 | -1.2857 | 1.470722 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 |
|---|---|---|---|---|
| 3 | 0 | 1.59788E-02 | -8.39908E-03 | -7.03569E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
