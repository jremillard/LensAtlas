# Zoom lens, 23 elements, 11 mm, f/2.1

- lens: US10670845B2/embodiment-3
- source: US10670845B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11
- f_number: 2.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 23 elements and one aspheric surface. The focal length is 11 mm at f/2.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 957.775 | 3 | 1.8061 / 40.9 | element 1 |
| 2 | 162.368 | 1.23 | air |  |
| 3 | 166.431 | 13.56 | 1.43387 / 95.1 | element 2 |
| 4 | -512.273 | 11.01 | air |  |
| 5 | 168.959 | 10.13 | 1.43387 / 95.1 | element 3 |
| 6 | 1495.081 | 0.2 | air |  |
| 7 | 154.612 | 11.65 | 1.43387 / 95.1 | element 4 |
| 8 | 38839.726 | 0.2 | air |  |
| 9 | 122.556 | 7.02 | 1.43387 / 95.1 | element 5 |
| 10 | 225.674 | 0.5 | air |  |
| 11 | 88.441 | 1 | 1.8515 / 40.8 | element 6 |
| 12 | 24.699 | 7.72 | air |  |
| 13 | -51.946 | 0.9 | 1.816 / 46.6 | element 7 |
| 14 | 72.344 | 0.7 | air |  |
| 15 | 49.97 | 6.54 | 1.8081 / 22.8 | element 8 |
| 16 | -55.423 | 3.44 | air |  |
| 17 | -36.505 | 1.1 | 1.816 / 46.6 | element 9 |
| 18 | -195.032 | 130.73 | air | asphere |
| 19 | -67.953 | 1.3 | 1.7725 / 49.6 | element 10 |
| 20 | 99.252 | 3.21 | 1.84666 / 23.8 | element 11 |
| 21 | -2050.578 | 18.04 | air |  |
| 22 | -396.308 | 4.27 | 1.60738 / 56.8 | element 12 |
| 23 | -71.051 | 0.15 | air |  |
| 24 | 148.116 | 4.32 | 1.51823 / 58.9 | element 13 |
| 25 | -208.979 | 5.61 | air |  |
| 26 | infinity | 1 | air | stop |
| 27 | 46.637 | 8.82 | 1.48749 / 70.2 | element 14 |
| 28 | -94.064 | 1.5 | 1.834 / 37.2 | element 15 |
| 29 | -259.814 | 0.15 | air |  |
| 30 | 34.514 | 7.64 | 1.48749 / 70.2 | element 16 |
| 31 | -361.353 | 1.5 | 1.883 / 40.8 | element 17 |
| 32 | 30.145 | 50 | air |  |
| 33 | infinity | 5.14 | 1.57501 / 41.5 | element 18 |
| 34 | -45.674 | 0.2 | air |  |
| 35 | 68.946 | 1.2 | 1.816 / 46.6 | element 19 |
| 36 | 24.087 | 7.8 | 1.51742 / 52.4 | element 20 |
| 37 | -89.159 | 0.2 | air |  |
| 38 | 30.821 | 5.69 | 1.497 / 81.5 | element 21 |
| 39 | -109.662 | 1.2 | 1.883 / 40.8 | element 22 |
| 40 | 37.479 | 1 | air |  |
| 41 | 20.136 | 2.86 | 1.51633 / 64.1 | element 23 |
| 42 | 23.282 | 3.8 | air |  |
| 43 | infinity | 33 | 1.60859 / 46.4 |  |
| 44 | infinity | 13.2 | 1.5168 / 64.2 |  |
| 45 | infinity | 8.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 11.0614 | -1.04495E-07 | 1.49273E-09 | -2.78561E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8.9 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10, 16, 18, 21, 25 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
