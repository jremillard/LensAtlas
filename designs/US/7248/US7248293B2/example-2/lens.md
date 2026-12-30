# Zoom lens, 10 elements, 5.06 mm, f/2.8

- lens: US7248293B2/example-2
- source: US7248293B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.06
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Image-sensing apparatus having a zoom lens system
that folds an optical path". It has 10 elements and 4 aspheric surfaces. The focal length is 5.06 mm
at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.135 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 11.402 | 2.55 | air |  |
| 3 | infinity | 9.3 | air |  |
| 4 | infinity | 0.215 | air |  |
| 5 | 22.3 | 1.881 | 1.7545 / 51.57 | element 2 |
| 6 | -33.074 | 0.733 | air |  |
| 7 | -15.126 | 1.26 | 1.522 / 52.2 | element 3, asphere |
| 8 | 4.9 | 1.234 | air | asphere |
| 9 | 8.789 | 1.25 | 1.84666 / 23.82 | element 4 |
| 10 | 20.658 | 7.628 | air |  |
| 11 | infinity | 7.265 | air |  |
| 12 | 13.178 | 1.606 | 1.8042 / 46.5 | element 5 |
| 13 | -46.16 | 0.1 | air |  |
| 14 | 6.395 | 4.573 | 1.48749 / 70.44 | element 6 |
| 15 | -13.997 | 0.01 | 1.514 / 42.83 | element 7 |
| 16 | -13.997 | 0.8 | 1.84666 / 23.82 | element 8 |
| 17 | 4.871 | 1.069 | air |  |
| 18 | 9.339 | 1.657 | 1.48749 / 70.44 | element 9 |
| 19 | -74.209 | 0.8 | air |  |
| 20 | 13.37 | 1.514 | 1.5251 / 56.38 | element 10, asphere |
| 21 | -23.62 | 2.065 | air | asphere |
| 22 | infinity | 1.273 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.6 | air |  |
| 24 | infinity | 0.65 | 1.5168 / 64.2 |  |
| 25 | infinity | 1.019097 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.4156785E-04 | -4.8834347E-06 | -9.5138192E-08 | 1.1109682E-08 |
| 8 | 0 | -8.0793632E-04 | -2.0935607E-05 | -1.6351163E-06 | 2.9151223E-08 |
| 20 | 0 | -1.6345142E-03 | 1.1768259E-04 | -9.9086438E-06 | 0 |
| 21 | 0 | -1.1021266E-03 | 7.4446434E-05 | -7.6965344E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.06 | mm | 0.0202 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
