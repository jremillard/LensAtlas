# Wide-angle lens, 14 elements, 14.35 mm, f/2.8

- lens: US4431273A/embodiment-4
- source: US4431273A
- example: Embodiment 4, in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.35
- f_number: 2.8
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type wide
angle lens system". It has 14 elements and one aspheric surface. The focal length is 14.35 mm at
f/2.8, with a half field of 57 degrees.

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
- Half field: 57.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.5 | 10 | 1.6031 / 60.7 | element 1 |
| 2 | 72.5 | 0.15 | air |  |
| 3 | 38 | 3.1 | 1.6935 / 53.4 | element 2 |
| 4 | 20 | 9.7 | air | asphere |
| 5 | 34.5 | 1.7 | 1.6968 / 55.5 | element 3 |
| 6 | 19 | 6.5 | air |  |
| 7 | 32.19 | 1.3 | 1.6935 / 53.4 | element 4 |
| 8 | 16.26 | 5.98 | air |  |
| 9 | infinity | 1.8 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.8 | air |  |
| 11 | 60.88 | 1.5 | 1.6968 / 55.5 | element 5 |
| 12 | 12.9 | 7.4 | 1.6034 / 38 | element 6 |
| 13 | -78.06 | 0.15 | air |  |
| 14 | 31.21 | 0.9 | 1.7725 / 49.8 | element 7 |
| 15 | 10.83 | 1.14 | air |  |
| 16 | 13.24 | 6 | 1.5112 / 51 | element 8 |
| 17 | -1390.49 | 2.5 | air |  |
| 18 | 1291.56 | 5.4 | 1.5112 / 51 | element 9 |
| 19 | -34.41 | 0.2 | air |  |
| 20 | 120.03 | 5.4 | 1.699 / 31.1 | element 10 |
| 21 | -18.03 | 2.15 | 1.5955 / 39.2 | element 11 |
| 22 | 51.01 | 1.15 | air |  |
| 23 | -79.66 | 0.8 | 1.9229 / 20.9 | element 12 |
| 24 | 29.65 | 5.1 | 1.4875 / 70.1 | element 13 |
| 25 | -16.11 | 0.15 | air |  |
| 26 | -756.14 | 2.75 | 1.7725 / 49.8 | element 14 |
| 27 | -32.78 | 36.495803 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A5 |
|---|---|---|---|---|
| 4 | 0 | 7.4564E-07 | -8.4905E-13 | 2.9939E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.35 | mm | 0.0574 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
