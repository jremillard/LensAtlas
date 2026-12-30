# Miniature camera lens, 2 elements, 1.59 mm, f/2.8

- lens: US8031415B2/example-7
- source: US8031415B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.59
- f_number: 2.8
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
portable terminal, and method for manufacturing imaging lens". It has 2 elements and 2 aspheric
surfaces. The focal length is 1.59 mm at f/2.8, with a half field of 29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.255 | air | stop |
| 2 | 1.021 | 0.191 | 1.55 / 58 | element 1, asphere |
| 3 | infinity | 0.789 | 1.44 / 35 |  |
| 4 | infinity | 0.15 | 1.6363 / 23 | element 2 |
| 5 | -4.135 | 0.937 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -7.33 | 8.06E-01 | -1.89E+00 | 4.55E+00 | -5.03E+00 |
| 5 | -5.97 | 2.87E-01 | 1.31E+00 | -4E+00 | 6.24E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.59 | mm | 0.00636 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
