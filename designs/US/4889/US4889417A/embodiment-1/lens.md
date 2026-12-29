# Projection lens, 4 elements, 171.43 mm, f/1.33

- lens: US4889417A/embodiment-1
- source: US4889417A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 171.43
- f_number: 1.33
- half_field_deg: not given
- magnification: -0.143
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Konishiroku Photo Industry Co., Ltd. from the patent "Projection lens for
television projector". It has 4 elements and 3 aspheric surfaces. The focal length is 171.43 mm at
f/1.33. It is used at a magnification of -0.143.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1377.443 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.49305 / 55 |  |
| 2 | infinity | 162 | air | asphere |
| 3 | 185.9 | 30 | 1.51841 / 64.1 | element 1 |
| 4 | -370.358 | 0.5 | air |  |
| 5 | 520 | 10.5 | 1.49305 / 55 | element 2 |
| 6 | -908.15 | 177 | air | asphere |
| 7 | -77.72 | 4 | 1.5871 / 30 | element 3, asphere |
| 8 | -91.5 | 5.83 | 1.4058 | element 4 |
| 9 | infinity | 10 | 1.54 |  |
| 10 | infinity | 0.05520238 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.0934E-08 | 5.9278E-12 | -7.0601E-16 | 2.1278E-20 |
| 6 | 88.047 | 5.9616E-08 | -1.0784E-12 | 3.9477E-16 | 1.576E-21 |
| 7 | -0.71157 | -3.4235E-08 | -3.0137E-12 | 3.7508E-16 | 3.6291E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 171.43 | mm | 0.686 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.143 but no object distance. The object distance and the
  last thickness are calculated from it.
