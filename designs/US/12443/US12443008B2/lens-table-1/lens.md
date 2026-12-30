# Projection lens, 8 elements, 11.061 mm, f/5.88

- lens: US12443008B2/lens-table-1
- source: US12443008B2
- example: Lens table 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.061
- f_number: 5.88
- half_field_deg: 43.48
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by SEIKO EPSON CORPORATION from the patent "Projection system and projector". It
has 8 elements with spherical surfaces only. The focal length is 11.061 mm at f/5.88, with a half
field of 43.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.478 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.6 | 3.412 | 1.5365 / 56 | element 1, conic |
| 2 | 33.26 | 4.94 | air | conic |
| 3 | 62.59 | 1.5 | 1.4875 / 70.2 | element 2 |
| 4 | 18.74 | 19.922 | air |  |
| 5 | 42.22 | 3.09 | 1.834 / 37.2 | element 3 |
| 6 | -46.68 | 0.50041 | air |  |
| 7 | infinity | 12.19 | air | stop |
| 8 | -307.14 | 1 | 1.5955 / 39.2 | element 4 |
| 9 | 15.05 | 8 | 1.497 / 81.5 | element 5 |
| 10 | -12.26 | 1.2 | 1.7552 / 27.5 | element 6 |
| 11 | -49.05 | 0.2 | air |  |
| 12 | -59.52 | 2.385 | 1.4875 / 70.2 | element 7 |
| 13 | -39.24 | 0.2 | air |  |
| 14 | 40.24 | 6.461 | 1.5365 / 56 | element 8 |
| 15 | -20.04 | 0.20019 | air |  |
| 16 | infinity | 23.925 | 1.5168 / 64.2 |  |
| 17 | infinity | 5.00318 | air |  |
| 18 | infinity | -0.003 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | 0.09448 |
| 2 | -101 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.061 | mm | 0.0442 | printed | lens table of Lens table 1 in text.md |
| bf | paraxial focus from the last surface with power |  | 29.125 | mm | 0.117 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
