# Zoom lens, 13 elements, 6.5 to 30.6 mm, f/3.65 to 5.65

- lens: US7907350B2/example-3
- source: US7907350B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 30.6
- f_number: 3.65 to 5.65
- half_field_deg: 31.5 to 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, method for
zooming, and method for vibration reduction". It has 13 elements and 4 aspheric surfaces. The focal
length is 6.5 to 30.6 mm at f/3.65 to 5.65, with a half field of 31.5 to 6.7 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.65 | 31.5 | 1.1945 | 11.4032 | 6.9585 | 3.2125 | 1.000229 |
| 2 | 15 | 4.67 | 13.6 | 6.9917 | 5.6059 | 2.1658 | 8.0052 | 1.000391 |
| 3 | 30.6 | 5.65 | 6.7 | 11.4976 | 1.1001 | 2.7858 | 7.3851 | 0.999997 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 10.6981 | 2.1 | air |  |
| 3 | infinity | 10.5 | 1.804 / 46.57 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 63.4799 | 1.8 | 1.816 / 46.62 | element 2 |
| 6 | -45.5382 | 0.1 | air | asphere |
| 7 | 20.036 | 2.6 | 1.49782 / 82.52 | element 3 |
| 8 | -16.4521 | d8 | air |  |
| 9 | -22.2518 | 0.9 | 1.816 / 46.62 | element 4 |
| 10 | 9.0739 | 1 | air | asphere |
| 11 | -10.4412 | 0.9 | 1.816 / 46.62 | element 5 |
| 12 | 9.376 | 1.8 | 1.84666 / 23.78 | element 6 |
| 13 | -25.5289 | d13 | air |  |
| 14 | infinity | 0.2 | air |  |
| 15 | 8.449 | 2.2 | 1.589129 / 61.25 | element 7, stop |
| 16 | -20.8665 | 0.1 | air | asphere |
| 17 | 8.1025 | 3.4 | 1.49782 / 82.52 | element 8 |
| 18 | -6.497 | 0.9 | 1.743997 / 44.79 | element 9 |
| 19 | 6.6331 | d19 | air |  |
| 20 | 10.6344 | 0.9 | 1.720467 / 34.71 | element 10 |
| 21 | 7.1416 | 2.6 | 1.49782 / 82.52 | element 11 |
| 22 | -19.211 | d22 | air | asphere |
| 23 | -69.2138 | 3.5 | 1.51633 / 64.14 | element 12 |
| 24 | -6.0271 | 0.9 | 1.755199 / 27.51 | element 13 |
| 25 | -23.9599 | 3.3195 | air |  |
| 26 | infinity | 1.65 | 1.54437 / 70.51 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.0329 | 3.479E-05 | 2.2566E-07 | -2.1282E-09 | 6.3103E-11 |
| 10 | 1.5562 | -4.979E-04 | 6.3851E-06 | -1.5965E-06 | 6.4407E-08 |
| 16 | -1.8998 | 1.0827E-04 | -1.4249E-06 | -1.4781E-07 | 4.36E-09 |
| 22 | 0 | 1.1216E-04 | 3.8228E-06 | -4.4883E-07 | 1.4098E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 30.6 | mm | 0.122 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
