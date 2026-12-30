# Telephoto lens, 3 elements, 23.4 mm, f/4.4

- lens: US11656533B2/embodiment-1
- source: US11656533B2
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.4
- f_number: 4.4
- half_field_deg: 4.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Sharp Sensing Technology Corporation from the patent "Optical system and camera
module". It has 3 elements and 6 aspheric surfaces. The focal length is 23.4 mm at f/4.4, with a
half field of 4.9 degrees.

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
- Half field: 4.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.694 | air |  |
| 2 | 5.343 | 2.372 | 1.544 / 55.93 | element 1, asphere |
| 3 | -5.184 | 0.059 | air | asphere |
| 4 | -5.764 | 1.361 | 1.65 / 21.53 | element 2, asphere |
| 5 | -8.227 | 0.048 | air | asphere |
| 6 | 47.217 | 0.851 | 1.544 / 55.93 | element 3, asphere |
| 7 | 2.924 | 13.119 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.736E-04 | 8.428E-06 | -1.411E-06 | 0 |
| 3 | 0 | 3.285E-03 | -6.316E-05 | 3.193E-06 | 0 |
| 4 | 0 | 1.806E-04 | 1.274E-04 | -2.031E-06 | 0 |
| 5 | 0 | -3.758E-04 | 1.392E-04 | -3.854E-06 | 0 |
| 6 | 0 | -6.854E-03 | 1.167E-03 | -9.539E-05 | 3.052E-06 |
| 7 | 0 | -1.237E-02 | 1.175E-03 | -7.002E-05 | -8.449E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.4 | mm | 0.0936 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
