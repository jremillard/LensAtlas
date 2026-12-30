# Zoom projection lens, 10 elements, 28.9 mm, f/3.83

- lens: US6710931B1/example-6
- source: US6710931B1
- example: Example 6, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.9
- f_number: 3.83
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens, and image pickup
apparatus and image projection apparatus using the same". It has 10 elements and one aspheric
surface. The focal length is 28.9 mm at f/3.83, with a half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.748 | 1.8 | 1.622992 / 58.2 | element 1 |
| 2 | 18.35 | 9.59 | air |  |
| 3 | -90.75 | 1.6 | 1.622992 / 58.2 | element 2 |
| 4 | 43.103 | 0.15 | air |  |
| 5 | 28.478 | 2.62 | 1.84666 / 23.8 | element 3 |
| 6 | 48 | 34.38 | air |  |
| 7 | 50.008 | 2 | 1.701536 / 41.2 | element 4 |
| 8 | -267.513 | 0.1 | air |  |
| 9 | 26.915 | 1 | 1.84666 / 23.8 | element 5 |
| 10 | 15.023 | 5.26 | 1.603112 / 60.6 | element 6 |
| 11 | -101.063 | 2 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | -68.91 | 0.8 | 1.688931 / 31.1 | element 7 |
| 14 | 13.828 | 2.64 | 1.84666 / 23.8 | element 8 |
| 15 | 39.654 | 14.09 | air |  |
| 16 | -90.382 | 1 | 1.58306 / 30.2 | element 9 |
| 17 | -205.313 | 0.4 | air | asphere |
| 18 | -190.913 | 2.42 | 1.51633 / 64.1 | element 10 |
| 19 | -29.325 | 38.988159 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 1.91256E-05 | 4.84357E-08 | -2.85693E-10 | 1.98932E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.9 | mm | 0.116 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 11, 15 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
