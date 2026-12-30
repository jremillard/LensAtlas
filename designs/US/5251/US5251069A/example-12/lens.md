# Miniature camera lens, 2 elements, 3.61 mm, f/2.4

- lens: US5251069A/example-12
- source: US5251069A
- example: Example 12, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 2.4
- half_field_deg: 39.6
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Asahi Kogaku Kogyo K.K. from the patent "Imaging lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 3.61 mm at f/2.4, with a half field of 39.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.236 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.587 | 1 | 1.5451 / 54.3 | element 1, asphere |
| 2 | 3.949 | 3.183 | air | asphere |
| 3 | 2.207 | 5.884 | 1.5451 / 54.3 | element 2, asphere |
| 4 | -9.032 | 1.8 | air | asphere |
| 5 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 6 | infinity | 1.826875 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.402 | 8.64316E-03 | -2.66607E-04 | 4.92237E-06 | 0 |
| 2 | 0.5789 | -9.86545E-03 | 1.68617E-03 | -9.83242E-05 | 8.24091E-08 |
| 3 | -1.1079 | -7.80549E-04 | 3.74558E-04 | 0 | 0 |
| 4 | -1.3098 | 2.09934E-02 | -1.65218E-02 | 1.1806E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
