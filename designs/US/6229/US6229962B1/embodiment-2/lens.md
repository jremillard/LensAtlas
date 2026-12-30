# Zoom lens, 11 elements, 5.2 mm, f/2.8

- lens: US6229962B1/embodiment-2
- source: US6229962B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.8
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens and camera using the same". It
has 11 elements and 2 aspheric surfaces. The focal length is 5.2 mm at f/2.8, with a half field of
39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.726 | 3.02 | 1.80518 / 25.42 | element 1 |
| 2 | 46.958 | 7.92 | 1.60311 / 60.64 | element 2 |
| 3 | -219.555 | 0.1 | air |  |
| 4 | 42.049 | 4.22 | 1.834 / 37.16 | element 3 |
| 5 | 113.373 | 1 | air |  |
| 6 | 34.905 | 1.01 | 1.7725 / 49.6 | element 4 |
| 7 | 9 | 6 | air |  |
| 8 | -18.322 | 1.01 | 1.816 / 46.62 | element 5 |
| 9 | 16 | 0.3 | air |  |
| 10 | 16.833 | 3.66 | 1.84666 / 23.78 | element 6, asphere |
| 11 | -44.925 | 26.3 | air |  |
| 12 | infinity | 3.73 | air | stop |
| 13 | -13.028 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | -20.86 | 1.15 | 1.62012 / 49.55 | element 8 |
| 15 | -20.453 | 8.89 | air |  |
| 16 | 31.685 | 6 | 1.67003 / 47.23 | element 9 |
| 17 | -28.987 | 8.26 | air | asphere |
| 18 | 34.822 | 1.5 | 1.84666 / 23.78 | element 10 |
| 19 | 13.128 | 8.95 | 1.60311 / 60.64 | element 11 |
| 20 | -28.467 | 18.734386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.67251E-05 | 7.33842E-09 | -4.3752E-09 | 1.82523E-11 |
| 17 | 0 | 3.4472E-05 | 5.04543E-08 | -7.56036E-10 | 1.55454E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 11, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
