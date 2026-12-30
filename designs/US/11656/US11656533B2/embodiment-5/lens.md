# Telephoto lens, 5 elements, 28.2 mm, f/4.4

- lens: US11656533B2/embodiment-5
- source: US11656533B2
- example: Embodiment 5, in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.2
- f_number: 4.4
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Sharp Sensing Technology Corporation from the patent "Optical system and camera
module". It has 5 elements and 10 aspheric surfaces. The focal length is 28.2 mm at f/4.4, with a
half field of 4.1 degrees.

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
- Half field: 4.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.485 | air |  |
| 2 | 11.36 | 3 | 1.544 / 55.93 | element 1, asphere |
| 3 | -17.655 | 1.453 | air | asphere |
| 4 | -50.473 | 1.66 | 1.65 / 21.53 | element 2, asphere |
| 5 | 16.752 | 1.8 | air | asphere |
| 6 | 25.575 | 2.824 | 1.535 / 55.69 | element 3, asphere |
| 7 | -6.783 | 0.15 | air | asphere |
| 8 | -12.136 | 1.335 | 1.65 / 21.53 | element 4, asphere |
| 9 | -7.813 | 0.03 | air | asphere |
| 10 | -14.778 | 0.822 | 1.535 / 55.69 | element 5, asphere |
| 11 | 4.414 | 10.51 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.977E-04 | 4.23E-06 | 0 | 0 |
| 3 | 0 | 2.213E-04 | -2.304E-06 | 0 | 0 |
| 4 | 0 | -1.57E-03 | -1.751E-05 | 1.241E-06 | 0 |
| 5 | 0 | -9.404E-04 | -1.275E-05 | 1.475E-06 | 0 |
| 6 | 0 | 4.302E-04 | -3.136E-05 | 0 | 0 |
| 7 | 0 | 8.809E-04 | -1.951E-05 | 0 | 0 |
| 8 | 0 | -1.094E-04 | -4.476E-05 | 7.647E-07 | 9.472E-08 |
| 9 | 0 | -2.198E-03 | 4.79E-04 | -3.889E-05 | 1.121E-06 |
| 10 | 0 | -2.414E-03 | 6.32E-04 | -3.91E-05 | -5.745E-08 |
| 11 | 0 | 3.584E-04 | -5.577E-05 | 4.458E-05 | -7.033E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.2 | mm | 0.113 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
