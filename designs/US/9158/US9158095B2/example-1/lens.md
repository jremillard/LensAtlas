# Miniature camera lens, 4 elements, 3.67 mm

- lens: US9158095B2/example-1
- source: US9158095B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.1
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Optical unit and imaging apparatus". It
has 4 elements and 6 aspheric surfaces. The focal length is 3.67 mm, with a half field of 31.5
degrees.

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
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.385 | 0.7 | 1.51 / 57.3 | element 1, asphere |
| 2 | infinity | 0.5 | 1.52 / 55 | stop |
| 3 | infinity | 0.05 | 1.6 / 30 | element 2 |
| 4 | 4.145 | 0.698 | air | asphere |
| 5 | 47.391 | 1.136 | 1.69 / 31.3 | element 3, asphere |
| 6 | -2.459 | 0.387 | air | asphere |
| 7 | -1.121 | 0.6 | 1.59 / 30 | element 4, asphere |
| 8 | -18.762 | 0.3 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.299 | -1.86E-02 | -4.14E-03 | -3.27E-03 | -6.95E-03 |
| 4 | 4.4 | 4.85E-02 | 5.43E-02 | -7.24E-02 | 1.25E-01 |
| 5 | 10 | 1.54E-02 | -1.79E-02 | 5.41E-03 | -1.77E-03 |
| 6 | -0.369 | 1.54E-02 | -1.79E-02 | 5.41E-03 | -1.77E-03 |
| 7 | -1.043 | 6.77E-02 | -7.18E-02 | 3.85E-02 | -7.26E-03 |
| 8 | 10 | 1.4E-02 | -2.28E-02 | 5.91E-03 | -5.67E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the same aspheric terms A4 to A10 for surfaces 5 and 6. This is probably a
  misprint; they are kept as printed.
- The patent prints the same aspheric terms A4 to A10 for surfaces 5 and 6. This is probably a
  misprint; they are kept as printed.
