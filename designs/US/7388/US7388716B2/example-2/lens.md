# Zoom lens, 7 elements, 5.9 to 16.89 mm, f/3.6 to 5.1

- lens: US7388716B2/example-2
- source: US7388716B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 16.89
- f_number: 3.6 to 5.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable magnification optical system and
imaging device". It has 7 elements and 3 aspheric surfaces. The focal length is 5.9 to 16.89 mm at
f/3.6 to 5.1. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.9 | 3.6 | not given | 10.373 | 5.403 | 0.923 |
| 2 | 11.81 | 4.2 | not given | 1.37 | 7.547 | 4.441 |
| 3 | 16.89 | 5.1 | not given | 1.231 | 14.969 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.369 | 0.8 | 1.95 / 40 | element 1 |
| 2 | 4.228 | 1.208 | air | asphere |
| 3 | 5.986 | 1.161 | 1.96771 / 23.59 | element 2 |
| 4 | 10.101 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.678 | 1.972 | 1.93741 / 42.03 | element 3, asphere |
| 7 | -8.488 | 0.71 | 1.6804 / 25.66 | element 4 |
| 8 | 3.227 | 0.611 | air |  |
| 9 | 12.031 | 0.75 | 1.6166 / 29.47 | element 5 |
| 10 | -51.127 | d10 | air |  |
| 11 | -10.276 | 0.7 | 1.96316 / 28.37 | element 6 |
| 12 | -23.992 | 0.1 | air |  |
| 13 | 13.168 | 1.986 | 1.68942 / 61.49 | element 7, asphere |
| 14 | -11.674 | d14 | air |  |
| 15 | infinity | 0.5 | 1.54426 / 69.6 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -0.00041223923 | -7.7261865e-05 | 5.6730025e-06 | -4.4555849e-07 |
| 6 | 0 | -0.00084276431 | -2.6657178e-05 | -3.7958002e-06 | 5.4324697e-08 |
| 13 | 0 | -0.00031597479 | 1.0345993e-07 | 3.1414158e-07 | -9.3589935e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.05 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11.81 | mm | 0.0472 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 16.89 | mm | 0.0676 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
