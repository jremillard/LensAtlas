# Camera lens, 4 elements, 1 mm, f/4.5

- lens: US4035063A/embodiment-3
- source: US4035063A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.5
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact wide-angle photographic lens
system with a short overall length". It has 4 elements and one aspheric surface. The focal length is
1 mm at f/4.5, with a half field of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.23348 | 0.1016 | 1.6228 / 57.1 | element 1 |
| 2 | -0.3878 | 0.0203 | 1.834 / 37.2 | element 2 |
| 3 | 0.53683 | 0.0947 | air |  |
| 4 | infinity | 0.0493 | 1.66672 / 48.3 | element 3 |
| 5 | -0.40185 | 0.1011 | air |  |
| 6 | -0.16154 | 0.0435 | 1.62041 / 60.3 | element 4 |
| 7 | -0.39902 | 0.0145 | air |  |
| 8 | infinity | 0.058 | 1.51633 / 64.2 | asphere |
| 9 | infinity | 0.416926 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.9 | 1.9575E+00 | 4.7586E+00 | -8.166E+01 | -1.3397E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.417 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
