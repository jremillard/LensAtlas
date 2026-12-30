# Miniature camera lens, 2 elements, 3.88 mm, f/4

- lens: US7088528B2/embodiment-1
- source: US7088528B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 4
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Single focus lens including a front
stop". It has 2 elements and 4 aspheric surfaces. The focal length is 3.88 mm at f/4, with a half
field of 31.4 degrees.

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
- Half field: 31.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3593 | 1.07 | 1.49023 / 57.5 | element 1, asphere |
| 2 | 2.0342 | 0.77 | air | asphere |
| 3 | 1.9183 | 0.76 | 1.49023 / 57.5 | element 2, asphere |
| 4 | 2.7125 | 1.47 | air | asphere |
| 5 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 6 | infinity | -0.001958 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.0745 | -1.8805E-03 | 2.1433E-01 | -2.1934E-03 | -8.4643E-02 | -7.6625E-04 | -5.516E-03 | -5.2935E-05 |
| 2 | -8.8053 | -1.4739E-04 | 1.3597E-01 | -8.9841E-03 | 1.1562E-01 | 1.1486E-03 | -6.2875E-02 | 2.8489E-04 |
| 3 | -5.8078 | -6.3892E-03 | 3.3547E-02 | -7.3035E-02 | 4.7785E-03 | 1.3592E-02 | 3.9501E-03 | -5.1694E-03 |
| 4 | -13.813 | 1.3748E-02 | 1.1463E-01 | -1.6157E-01 | 1.8012E-02 | 4.24E-02 | -1.2415E-02 | -5.754E-03 |

| surface | A10 | A11 |
|---|---|---|
| 1 | 7.8333E-03 | -1.562E-07 |
| 2 | 1.484E-02 | 7.2171E-07 |
| 3 | 1.236E-03 | 0 |
| 4 | 2.2176E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
