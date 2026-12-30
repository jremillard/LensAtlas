# Zoom lens, 6 elements, 6.45 mm, f/2.82

- lens: US7339749B2/example-1
- source: US7339749B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.45
- f_number: 2.82
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation and Olympus Imaging Corp. from the patent "Zoom lens and imaging
system incorporating it". It has 6 elements and 4 aspheric surfaces. The focal length is 6.45 mm at
f/2.82.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.28 | 1.5 | 1.80495 / 40.9 | element 1 |
| 2 | 5.964 | 1.98 | air | asphere |
| 3 | 9.004 | 2.3 | 1.84666 / 23.78 | element 2 |
| 4 | 17.26 | 14.87 | air |  |
| 5 | infinity | 0.15 | air | stop |
| 6 | 9.068 | 2 | 1.58223 / 59.38 | element 3, asphere |
| 7 | -20.88 | 0.15 | air | asphere |
| 8 | 7.721 | 2.68 | 1.72916 / 54.68 | element 4 |
| 9 | -7.721 | 0.7 | 1.64769 / 33.79 | element 5 |
| 10 | 3.968 | 5.32 | air |  |
| 11 | -200 | 2.2 | 1.52542 / 55.78 | element 6 |
| 12 | -9.233 | 1.89 | air | asphere |
| 13 | infinity | 0.77 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.8 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.0917 | -3.42E-04 | 4.94E-06 | -1.26E-06 | 4.54E-08 | -1.07E-09 |
| 6 | -1.35 | -8.81E-05 | 1.5E-05 | -5.43E-07 | -8.41E-09 | 0 |
| 7 | 0.359 | 8.86E-05 | 1.94E-05 | -6.38E-07 | -8.41E-09 | 0 |
| 12 | -0.911 | 3.21E-04 | -9.52E-06 | 3.83E-07 | -8.41E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.45 | mm | 0.0258 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 10, 12 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
