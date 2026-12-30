# Wide-angle lens, 3 elements, 0.273 mm, f/3.25

- lens: US12174343B2/example-11
- source: US12174343B2
- example: Example 11, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.273
- f_number: 3.25
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ikemori; Keiji from the patent "Imaging optical system". It has 3 elements and
8 aspheric surfaces. The focal length is 0.273 mm at f/3.25, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5.142 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air |  |
| 2 | infinity | 0.141 | 1.5311 / 55.634 | asphere |
| 3 | infinity | 0.043 | air | asphere |
| 4 | -0.37496 | 0.177 | 1.6349 / 23.945 | element 1, asphere |
| 5 | -0.30569 | 0.085 | air | asphere |
| 6 | infinity | 0.071 | air | stop |
| 7 | -0.48652 | 0.181 | 1.5311 / 55.634 | element 2, asphere |
| 8 | -0.16989 | 0.1 | air | asphere |
| 9 | 0.83415 | 0.162 | 1.5311 / 55.634 | element 3, asphere |
| 10 | -3.99663 | 0.12511 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.32836E+00 | -1.55438E+01 | -1.41717E+01 | -1.63171E+02 | 6.17353E+02 | 1.10256E+04 |
| 3 | 0 | 1.64151E+01 | 1.46452E+01 | -3.38912E+02 | -5.85873E+03 | -1.86339E+05 | -4.65676E+06 |
| 4 | -17.5374 | 1.41791E+01 | -6.74238E+01 | -1.30252E+02 | -1.82588E+02 | 4.89228E+04 | 1.25134E+06 |
| 5 | -12.8678 | -9.41961E+00 | 7.20759E+01 | 1.65486E+02 | -2.84383E+04 | -5.79999E+05 | 1.00497E+08 |
| 7 | 2.3672 | -1.26715E+01 | 6.17218E+02 | 2.52732E+05 | 1.73377E+07 | 8.27034E+07 | -2.15756E+11 |
| 8 | -0.9986 | 1.52868E+00 | -7.21124E+01 | 7.03914E+03 | 2.45533E+05 | 7.79151E+06 | 2.92319E+08 |
| 9 | 6.6857 | 5.81604E+00 | -2.34589E+01 | -1.11135E+02 | -1.29976E+03 | -1.58222E+04 | -2.68141E+05 |
| 10 | 20 | -3.97802E+00 | -2.06706E+01 | -2.53867E+01 | 2.87569E+02 | -1.94959E+03 | -1.83457E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.273 | mm | 0.006 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
