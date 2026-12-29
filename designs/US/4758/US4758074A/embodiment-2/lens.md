# Projection lens, 4 elements, 100 mm, f/1.05

- lens: US4758074A/embodiment-2
- source: US4758074A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 1.05
- half_field_deg: not given
- magnification: -0.126
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Minolta Camera Kabushiki Kaisha from the patent "Video projector lens system".
It has 4 elements and 2 aspheric surfaces. The focal length is 100 mm at f/1.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 950.983 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.3 | 26.15 | 1.491 / 57.8 | element 1, asphere |
| 2 | -331.99 | 21.95 | air |  |
| 3 | 1030.59 | 6.54 | 1.592 / 30.9 | element 2 |
| 4 | 75.64 | 8.5 | air |  |
| 5 | 87.51 | 22.23 | 1.62 / 60.3 | element 3 |
| 6 | -100 | 49.12 | air |  |
| 7 | -42.09 | 4.67 | 1.491 / 57.8 | element 4, asphere |
| 8 | infinity | 0.01 | air |  |
| 9 | infinity | 22.76 | 1.536 / 50.7 | face plate |
| 10 | infinity | 0.911960 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.6893E-07 | -1.0637E-10 | 1.4122E-15 | 4.9309E-19 | -1.3292E-21 |
| 7 | 0 | 2.4629E-06 | -7.1711E-09 | 1.0783E-11 | -7.0781E-15 | 1.8469E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.126, like the distance of the
  image.
