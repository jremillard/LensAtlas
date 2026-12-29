# Projection lens, 11 elements, 8.368 mm, f/3

- lens: US6542316B2/embodiment-3
- source: US6542316B2
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.368
- f_number: 3
- half_field_deg: 46.7
- magnification: -0.0134
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle projection lens and a
projection-type image display device". It has 11 elements and 2 aspheric surfaces. The focal length
is 8.368 mm at f/3, with a half field of 46.7 degrees. It is used at a magnification of -0.0134.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 591.55 from surface 1.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.7 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 279.112 | 7.9 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 279.112 | 1.65 | air | asphere |
| 3 | 75.173 | 3.54 | 1.7859 / 44.2 | element 2 |
| 4 | 25.091 | 9.22 | air |  |
| 5 | 62.401 | 3.5 | 1.834 / 37.2 | element 3 |
| 6 | 23.965 | 11.74 | air |  |
| 7 | -52.261 | 3 | 1.7725 / 49.6 | element 4 |
| 8 | 109.727 | 4.68 | air |  |
| 9 | 58.067 | 2.83 | 1.84666 / 23.9 | element 5 |
| 10 | 36.862 | 18.01 | 1.61293 / 37 | element 6 |
| 11 | -40.702 | 55.96 | air |  |
| 12 | 48.468 | 3 | 1.84666 / 23.9 | element 7 |
| 13 | 207.724 | 11.73 | air |  |
| 14 | infinity | 13.32 | air | stop |
| 15 | -19.513 | 1.01 | 1.84666 / 23.9 | element 8 |
| 16 | 29.283 | 6.84 | 1.48749 / 70.2 | element 9 |
| 17 | -20.093 | 0.47 | air |  |
| 18 | 62.223 | 5.46 | 1.48749 / 70.2 | element 10 |
| 19 | -29.213 | 0.3 | air |  |
| 20 | 92.477 | 4.19 | 1.69895 / 30.1 | element 11 |
| 21 | -63.528 | 11.32 | air |  |
| 22 | infinity | 23 | 1.51633 / 64.1 |  |
| 23 | infinity | 2.75 | air |  |
| 24 | infinity | 3 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.02741045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.820769 | 6.85213E-06 | -2.86447E-09 | 1.5019E-12 | -1.94563E-16 |
| 2 | -0.800748 | 6.07445E-06 | -3.2156E-09 | 9.11092E-13 | -1.70848E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.3684373 | mm | 0.0335 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.
