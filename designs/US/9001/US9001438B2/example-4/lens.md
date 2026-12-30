# Camera lens, 5 elements, 4.1 mm, f/2.4

- lens: US9001438B2/example-4
- source: US9001438B2
- example: Example 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2.4
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging device". It has 5
elements with spherical surfaces only. The focal length is 4.1 mm at f/2.4, with a half field of
34.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.02 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.442 | 0.517 | 1.535 / 56.3 | element 1 |
| 2 | -7.985 | 0.04 | air |  |
| 3 | infinity | 0.05 | air | stop |
| 4 | 36.736 | 0.35 | 1.535 / 56.3 | element 2 |
| 5 | 47.42 | 0.04 | air |  |
| 6 | 4.213 | 0.3 | 1.615 / 25.6 | element 3 |
| 7 | 2.003 | 0.759 | air | conic |
| 8 | -3.547 | 0.696 | 1.535 / 56.3 | element 4, conic |
| 9 | -1.476 | 0.111 | air | conic |
| 10 | 1.797 | 0.55 | 1.535 / 56.3 | element 5, conic |
| 11 | 0.976 | 0.738 | air | conic |
| 12 | infinity | 0.15 | 1.518 / 64.1 |  |
| 13 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 7 | 0.35 |
| 8 | 0.42 |
| 9 | -9.07 |
| 10 | -5.21 |
| 11 | -5.82 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
