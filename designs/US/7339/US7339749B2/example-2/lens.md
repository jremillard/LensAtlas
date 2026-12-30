# Zoom lens, 6 elements, 6.45 mm, f/2.81

- lens: US7339749B2/example-2
- source: US7339749B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.45
- f_number: 2.81
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation and Olympus Imaging Corp. from the patent "Zoom lens and imaging
system incorporating it". It has 6 elements and 4 aspheric surfaces. The focal length is 6.45 mm at
f/2.81.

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
| 1 | 89.04 | 1.5 | 1.8061 / 40.73 | element 1 |
| 2 | 5.91 | 1.98 | air | asphere |
| 3 | 9 | 2.3 | 1.84666 / 23.78 | element 2 |
| 4 | 17.81 | 14.86 | air |  |
| 5 | infinity | 0.15 | air | stop |
| 6 | 8.87 | 2.08 | 1.58223 / 59.46 | element 3, asphere |
| 7 | -22.02 | 0.15 | air | asphere |
| 8 | 7.51 | 2.6 | 1.72916 / 54.68 | element 4 |
| 9 | -7.78 | 0.7 | 1.64769 / 33.79 | element 5 |
| 10 | 3.88 | 5.34 | air |  |
| 11 | -200 | 2.2 | 1.52542 / 55.78 | element 6 |
| 12 | -9.255 | 1.91 | air | asphere |
| 13 | infinity | 0.77 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.8 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.2174 | -4.19E-04 | -8.48E-07 | -1.32E-06 | 5.87E-08 | -1.93E-09 |
| 6 | -0.7397 | -2.03E-04 | 1.55E-05 | -4.53E-07 | -1.63E-08 | 0 |
| 7 | -0.2624 | 6.05E-05 | 2.04E-05 | -5.18E-07 | -1.63E-08 | 0 |
| 12 | -1.0722 | 2.72E-04 | -1.15E-05 | 6.22E-07 | -1.63E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.45 | mm | 0.0258 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 10, 12 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
