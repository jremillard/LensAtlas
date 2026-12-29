# Projection lens, 6 elements, 22.93 mm, f/3.71

- lens: US5822129A/embodiment-3
- source: US5822129A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.93
- f_number: 3.71
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Nikon Corporation from the patent "Projection lens system". It has 6 elements
and 4 aspheric surfaces. The focal length is 22.93 mm at f/3.71, with a half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120 | 7 | 1.49108 / 57.57 | element 1, asphere |
| 2 | 95 | 3 | air | asphere |
| 3 | 128.0936 | 2 | 1.4645 / 65.77 | element 2 |
| 4 | 25.0438 | 61 | air |  |
| 5 | -30 | 5 | 1.49108 / 57.57 | element 3, asphere |
| 6 | -35 | 6 | air | asphere |
| 7 | 2958.7019 | 17 | 1.6968 / 55.6 | element 4 |
| 8 | -31.7573 | 10 | air |  |
| 9 | 48.9228 | 1.5 | 1.860741 / 23.01 | element 5 |
| 10 | 21.5651 | 18 | 1.6968 / 55.6 | element 6 |
| 11 | 82.2723 | 31.664568 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.7248E-06 | -9.84819E-10 | 6.85046E-13 |
| 2 | 0 | -2.21633E-06 | -7.99371E-11 | 6.54207E-13 |
| 5 | 0 | 1.3492E-05 | -6.87413E-08 | 2.29989E-10 |
| 6 | 0 | 2.23589E-05 | 2.07873E-09 | 7.51985E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.93 | mm | 0.0917 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
