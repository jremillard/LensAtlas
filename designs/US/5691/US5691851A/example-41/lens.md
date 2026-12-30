# Zoom lens, 15 elements, 29 mm, f/3.12

- lens: US5691851A/example-41
- source: US5691851A
- example: Example 41, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29
- f_number: 3.12
- half_field_deg: 36.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements and one
aspheric surface. The focal length is 29 mm at f/3.12, with a half field of 36.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -297.03 | 1.3 | 1.77259 / 49.6 | element 1 |
| 2 | 29.39 | 1.13 | air |  |
| 3 | 47.46 | 1.2 | 1.69679 / 55.5 | element 2 |
| 4 | 25.11 | 0.3 | air |  |
| 5 | 25.73 | 2.5 | 1.80518 / 25.4 | element 3 |
| 6 | 53.07 | 8.5 | air |  |
| 7 | 26.63 | 1 | 1.84665 / 23.8 | element 4 |
| 8 | 15.07 | 2.9 | 1.48749 / 70.2 | element 5 |
| 9 | 128.19 | 0.2 | air |  |
| 10 | 17.88 | 0.2 | 1.60311 / 60.7 | element 6 |
| 11 | -148.99 | 1.8 | air |  |
| 12 | -25.44 | 1 | 1.71999 / 50.3 | element 7 |
| 13 | 23.54 | 2.5 | 1.68893 / 31.1 | element 8 |
| 14 | -100.91 | 4.8 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | -66.17 | 0.8 | 1.48749 / 70.2 | element 9 |
| 17 | 20.3 | 2.68 | 1.78589 / 44.2 | element 10 |
| 18 | -24.52 | 0.21 | air |  |
| 19 | 206.69 | 4.16 | 1.48749 / 70.2 | element 11 |
| 20 | -13.39 | 1.1 | 1.80518 / 25.4 | element 12 |
| 21 | -44.24 | 11.84 | air | asphere |
| 22 | -68.32 | 2.56 | 1.84665 / 23.8 | element 13 |
| 23 | -26.63 | 0.2 | air |  |
| 24 | -29.94 | 1.3 | 1.804 / 46.6 | element 14 |
| 25 | -281.2 | 3.2 | air |  |
| 26 | -22.29 | 1.5 | 1.77249 / 49.6 | element 15 |
| 27 | 2631.38 | 7.50752 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 21 | -5.761 | 1.538E-05 | 8.104E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29 | mm | 0.116 | printed | lens table of Example 41 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 11, 14, 21 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
