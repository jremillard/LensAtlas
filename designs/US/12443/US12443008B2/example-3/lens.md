# Projection lens, 10 elements, 8.308 mm, f/7.82

- lens: US12443008B2/example-3
- source: US12443008B2
- example: Example 3, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.308
- f_number: 7.82
- half_field_deg: 51.6
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by SEIKO EPSON CORPORATION from the patent "Projection system and projector". It
has 10 elements with spherical surfaces only. The focal length is 8.308 mm at f/7.82, with a half
field of 51.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.604 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.02 | 2.072 | 1.5365 / 56 | element 1, conic |
| 2 | -33.75 | 4.102 | air | conic |
| 3 | 68.89 | 1.5 | 1.8348 / 42.7 | element 2 |
| 4 | 12.07 | 19.186 | air |  |
| 5 | 47.56 | 3.786 | 1.8697 / 20 | element 3 |
| 6 | -57.07 | 0.50041 | air |  |
| 7 | infinity | 0.885 | air | stop |
| 8 | -916.94 | 2 | 1.5163 / 64.1 | element 4 |
| 9 | -272.61 | 5.811 | air |  |
| 10 | 24.2 | 1.242 | 1.6034 / 38 | element 5 |
| 11 | 10.47 | 7.998 | 1.497 / 81.5 | element 6 |
| 12 | -10.51 | 1.2 | 1.9037 / 31.3 | element 7 |
| 13 | 72.7 | 0.348 | air |  |
| 14 | 328.27 | 2.929 | 1.5365 / 56 | element 8 |
| 15 | -19.18 | 0.2 | air |  |
| 16 | 53.28 | 8.705 | 1.497 / 81.5 | element 9 |
| 17 | -14.52 | 0.2 | air |  |
| 18 | -11.86 | 2.336 | 1.5365 / 56 | element 10, conic |
| 19 | -11.61 | 0.2 | air | conic |
| 20 | infinity | 23.93 | 1.5168 / 64.2 |  |
| 21 | infinity | 5.03 | air |  |
| 22 | infinity | -0.03 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -2.15602 |
| 2 | -100 |
| 18 | -0.162095 |
| 19 | -0.485731 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.308 | mm | 0.0332 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface with power |  | 29.125 | mm | 0.117 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
