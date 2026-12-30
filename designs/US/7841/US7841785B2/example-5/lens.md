# Miniature camera lens, 4 elements, 2.964 mm, f/2.8

- lens: US7841785B2/example-5
- source: US7841785B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.964
- f_number: 2.8
- half_field_deg: 30.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
portable terminal, and method for manufacturing imaging lens". It has 4 elements and 4 aspheric
surfaces. The focal length is 2.964 mm at f/2.8, with a half field of 30.56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.808 | 0.489 | 1.5071 / 54 | element 1, asphere |
| 2 | infinity | 0.3 | 1.6492 / 29.92 | stop |
| 3 | infinity | 0.08 | 1.5737 / 29 | element 2 |
| 4 | 2.301 | 0.373 | air | asphere |
| 5 | -1.948 | 0.1 | 1.5071 / 54 | element 3, asphere |
| 6 | infinity | 0.695 | 1.6492 / 29.92 |  |
| 7 | infinity | 0.68 | 1.5071 / 54 | element 4 |
| 8 | 18.783 | 0.463 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.12 | 1.3E-02 | 2.66E-02 | 1.51E-01 | -1.54E-01 | -2.05E-01 | 2.63E+00 | -3.72E+00 |
| 4 | 16.3 | 3.2E-02 | 2.71E-01 | -9.96E-01 | 1.63E+00 | -2.38E+00 | 7.12E+01 | -3.52E+00 |
| 5 | 10.4 | -4.11E-01 | 3.07E-01 | -4.63E+00 | 9.15E+00 | -4.59E+00 | -7.14E+01 | -2.51E+01 |
| 8 | -36000 | -3.72E-02 | -1.36E-01 | 5.58E-02 | 2.95E-03 | -1.45E-02 | -4.84E-03 | 4.32E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 3.33E+00 | 2.59E+00 |
| 4 | -4.13E+01 | -5.28E+02 |
| 5 | -6.52E+01 | -1.88E+02 |
| 8 | 2.28E-03 | -1.37E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.964 | mm | 0.0119 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
