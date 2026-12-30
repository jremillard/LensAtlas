# Miniature camera lens, 4 elements, 2.874 mm, f/3.5

- lens: US7841785B2/example-8
- source: US7841785B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.874
- f_number: 3.5
- half_field_deg: 31.06
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
portable terminal, and method for manufacturing imaging lens". It has 4 elements and 4 aspheric
surfaces. The focal length is 2.874 mm at f/3.5, with a half field of 31.06 degrees.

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
- Half field: 31.06 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.879 | 0.256 | 1.5071 / 54 | element 1, asphere |
| 2 | infinity | 0.309 | 1.4874 / 70.44 | stop |
| 3 | infinity | 0.074 | 1.5071 / 54 | element 2 |
| 4 | 1.416 | 0.784 | air | asphere |
| 5 | 3.214 | 0.098 | 1.5071 / 54 | element 3, asphere |
| 6 | infinity | 0.5 | 1.8337 / 23.49 |  |
| 7 | infinity | 0.206 | 1.5071 / 54 | element 4 |
| 8 | 4.295 | 0.953 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.0348 | 3.23E-03 | 1.38E-01 | 5.16E-02 | -2.95E+00 | 3.49E-01 | 4.45E+01 |
| 4 | 2.87 | 1.91E-01 | -8.83E-02 | 3.15E+00 | -4.04E+00 | -6.85E+00 | -7.51E-01 |
| 5 | -5.52 | -2.06E-01 | 1.79E-02 | 1.26E-03 | -5.12E-02 | -3.94E-02 | 5.47E-02 |
| 8 | 3.91 | -9.39E-02 | -3.38E-02 | 9.85E-03 | 9.67E-05 | -3.65E-03 | 5.1E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.874 | mm | 0.0115 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints f = 2.894 mm, and that of example 9 prints 2.874 mm. The two numbers are
  exchanged: example 17 is the lens of example 9 with a shifted stop and prints 2.897 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
