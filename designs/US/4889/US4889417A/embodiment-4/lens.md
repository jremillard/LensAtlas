# Projection lens, 4 elements, 160 mm, f/1.33

- lens: US4889417A/embodiment-4
- source: US4889417A
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 160
- f_number: 1.33
- half_field_deg: not given
- magnification: -0.143
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Konishiroku Photo Industry Co., Ltd. from the patent "Projection lens for
television projector". It has 4 elements and 3 aspheric surfaces. The focal length is 160 mm at
f/1.33. It is used at a magnification of -0.143.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1258.449 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.49305 / 55 | element 1 |
| 2 | 800 | 154 | air | asphere |
| 3 | 194.117 | 31 | 1.51841 / 64.1 | element 2 |
| 4 | -309.555 | 0.5 | air |  |
| 5 | 361.568 | 15 | 1.49305 / 55 | element 3 |
| 6 | -874.814 | 170 | air | asphere |
| 7 | -90.658 | 4 | 1.49305 / 58.3 | element 4, asphere |
| 8 | infinity | 7.7 | air |  |
| 9 | infinity | 10 | 1.54 |  |
| 10 | infinity | 0.03226305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 5.4817E-08 | 7.36537E-12 | -7.59099E-16 | 2.2579E-20 |
| 6 | 68.3274 | 6.06811E-08 | -4.44908E-13 | 2.92297E-16 | 1.91941E-22 |
| 7 | -0.72396 | -1.50134E-07 | 7.96835E-12 | 4.82446E-16 | 4.36936E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 160 | mm | 0.64 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.143 but no object distance. The object distance and the
  last thickness are calculated from it.
