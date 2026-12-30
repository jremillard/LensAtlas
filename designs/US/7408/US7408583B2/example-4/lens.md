# Zoom lens, 12 elements, 4.65 to 21.39 mm, f/2.8 to 4.74

- lens: US7408583B2/example-4
- source: US7408583B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.65 to 21.39
- f_number: 2.8 to 4.74
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Camera, Inc. from the patent "Taking lens apparatus". It has 12
elements and 5 aspheric surfaces. The focal length is 4.65 to 21.39 mm at f/2.8 to 4.74. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.65 | 2.8 | not given | 1.787 | 20.132 | 0.586 | 2.641 | 2.069 | 1.19102 |
| 2 | 10.7 | 3.7 | not given | 2.959 | 6.055 | 7.312 | 9.825 | 1.065 | 1.19166 |
| 3 | 21.39 | 4.74 | not given | 1.2 | 0.7 | 0.715 | 24 | 0.6 | 1.201559 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.684 | 0.9 | 1.7545 / 51.57 | element 1 |
| 2 | 8.835 | 2.5 | air |  |
| 3 | infinity | 9.8 | 1.84666 / 23.82 |  |
| 4 | infinity | d4 | air |  |
| 5 | -11.414 | 1.2 | 1.522 / 52.2 | element 2, asphere |
| 6 | 18.668 | 0.92 | air | asphere |
| 7 | 14.124 | 1.5 | 1.80518 / 25.43 | element 3 |
| 8 | 89.378 | d8 | air |  |
| 9 | 15.76 | 2.27 | 1.7545 / 51.57 | element 4 |
| 10 | -18.349 | 0.35 | air |  |
| 11 | -31.434 | 0.8 | 1.84506 / 23.66 | element 5 |
| 12 | 58.279 | d12 | air | asphere |
| 13 | infinity | 0.722 | air | stop |
| 14 | 7.07 | 3.262 | 1.7545 / 51.57 | element 6 |
| 15 | -68.783 | 0.01 | 1.514 / 42.83 | element 7 |
| 16 | -68.783 | 0.8 | 1.8075 / 35.43 | element 8 |
| 17 | 5.297 | 1.121 | air |  |
| 18 | 8.058 | 0.9 | 1.8042 / 46.5 | element 9 |
| 19 | 4.975 | 0.01 | 1.514 / 42.83 | element 10 |
| 20 | 4.975 | 2.275 | 1.54072 / 47.2 | element 11 |
| 21 | 55.131 | d21 | air |  |
| 22 | -5.314 | 2 | 1.522 / 52.2 | element 12, asphere |
| 23 | -4.081 | d23 | air | asphere |
| 24 | infinity | 1.667 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.556 | air |  |
| 26 | infinity | 0.833 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.9404962E-03 | -7.2306807E-05 | 1.7014805E-06 | -1.8473122E-08 |
| 6 | 0 | 1.7248932E-03 | -6.7033494E-05 | 1.4953168E-06 | -1.5314923E-08 |
| 12 | 0 | 1.2962356E-04 | -6.4502263E-07 | 5.7374965E-08 | 0 |
| 22 | 0 | 1.4398755E-03 | -3.487604E-04 | 3.9600244E-05 | -1.8945983E-06 |
| 23 | 0 | 3.1105119E-03 | -1.0368421E-04 | 9.2555931E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.65 | mm | 0.0186 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 10.7 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 21.39 | mm | 0.0856 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
