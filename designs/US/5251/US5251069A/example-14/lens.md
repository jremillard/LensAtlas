# Miniature camera lens, 2 elements, 3.6 mm, f/3.2

- lens: US5251069A/example-14
- source: US5251069A
- example: Example 14, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 3.2
- half_field_deg: 39.7
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Asahi Kogaku Kogyo K.K. from the patent "Imaging lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 3.6 mm at f/3.2, with a half field of 39.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.235 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.678 | 1 | 1.5451 / 54.3 | element 1, asphere |
| 2 | 4.207 | 3.531 | air | asphere |
| 3 | 2.127 | 5.315 | 1.5451 / 54.3 | element 2, asphere |
| 4 | -23.109 | 1.8 | air | asphere |
| 5 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 6 | infinity | 1.753721 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.2907 | 8.69606E-03 | -2.81279E-04 | 5.70323E-06 |
| 2 | 0.7535 | -7.53936E-03 | 1.46128E-03 | -8.611E-05 |
| 3 | -1.2243 | 2.49318E-03 | 4.53902E-04 | 0 |
| 4 | -1.3098 | 1.67431E-02 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
