# Projection lens, 11 elements, 8.368 mm, f/3

- lens: US6542316B2/table-1
- source: US6542316B2
- example: Table 1, in text.md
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

- Object at a distance of 592.07 from surface 1.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.7 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 256.842 | 8 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 256.842 | 0.6 | air | asphere |
| 3 | 60.393 | 3.5 | 1.7859 / 44.2 | element 2 |
| 4 | 25.271 | 9.25 | air |  |
| 5 | 66.247 | 3 | 1.834 / 37.2 | element 3 |
| 6 | 22.532 | 12.1 | air |  |
| 7 | -46.803 | 2.5 | 1.7859 / 44.2 | element 4 |
| 8 | 100.989 | 3.01 | air |  |
| 9 | 48.807 | 2.12 | 1.84666 / 23.9 | element 5 |
| 10 | 31.833 | 18 | 1.60342 / 38 | element 6 |
| 11 | -42.353 | 57.42 | air |  |
| 12 | 48.347 | 3 | 1.84666 / 23.9 | element 7 |
| 13 | 490.773 | 13.66 | air |  |
| 14 | infinity | 13.12 | air | stop |
| 15 | -18.87 | 1.35 | 1.84666 / 23.9 | element 8 |
| 16 | 29.279 | 6.64 | 1.48749 / 70.2 | element 9 |
| 17 | -19.773 | 0.3 | air |  |
| 18 | 57.642 | 6 | 1.48749 / 70.2 | element 10 |
| 19 | -28.187 | 0.3 | air |  |
| 20 | 102.647 | 4.26 | 1.68893 / 31.1 | element 11 |
| 21 | -68.56 | 11 | air |  |
| 22 | infinity | 23 | 1.51633 / 64.1 |  |
| 23 | infinity | 2.75 | air |  |
| 24 | infinity | 3 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.026989 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.821 | 6.86704E-06 | -2.84461E-09 | 1.50993E-12 | -1.94E-16 |
| 2 | -0.801 | 6.0171E-06 | -3.21297E-09 | 9.1878E-13 | -1.67004E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.3684373 | mm | 0.0335 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.
