# Projection lens, 5 elements, 79.567 mm

- lens: US5179398A/table-1
- source: US5179398A
- example: Table 1, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 79.567
- f_number: not given
- half_field_deg: not given
- magnification: -0.01667
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Projector and image
adjustment method". It has 5 elements and 2 aspheric surfaces. The focal length is 79.567 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4686.15 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -115.099 | 3 | 1.48749 / 70.2 | element 1 |
| 2 | 106.378 | 110.59 | air |  |
| 3 | 155.211 | 5 | 1.783 / 36.1 | element 2 |
| 4 | -876.56 | 40.15 | air |  |
| 5 | 131.974 | 2.5 | 1.80518 / 25.4 | element 3 |
| 6 | 51.998 | 9 | 1.62299 / 58.2 | element 4 |
| 7 | -342.019 | 148.146 | air |  |
| 8 | 52.5 | 5 | 1.49176 | element 5, asphere |
| 9 | infinity | 10.043 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -121.79 | 7.14012E-06 | -3.96681E-09 |
| 9 | 0.31037 | 6.79693E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 79.567 | mm | 0.318 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.01667. The printed image distance
  agrees with it.
