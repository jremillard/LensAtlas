# Camera lens, 10 elements, 100 mm, f/2

- lens: US5477388A/embodiment-12
- source: US5477388A
- example: Embodiment 12, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon corporation from the patent "Inverse telescopic wide angle lens". It has 10
elements and one aspheric surface. The focal length is 100 mm at f/2, with a half field of 42
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2055 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.393 | 6.161 | 1.63246 / 63.8 | element 1 |
| 2 | 49.452 | 31.626 | air | asphere |
| 3 | 324.095 | 9.858 | 1.80411 / 46.5 | element 2 |
| 4 | 65.635 | 62.02 | 1.66755 / 42 | element 3 |
| 5 | -102.654 | 8.215 | 1.58913 / 61.1 | element 4 |
| 6 | -774.419 | 0.411 | air |  |
| 7 | 131.479 | 36.555 | 1.56883 / 56 | element 5 |
| 8 | -5039.657 | 15.813 | air |  |
| 9 | 253.995 | 32.037 | 1.67003 / 47.1 | element 6 |
| 10 | -176.61 | 10.268 | 1.7847 / 26.1 | element 7 |
| 11 | 133.906 | 10.884 | air |  |
| 12 | -361.549 | 12.322 | 1.60311 / 60.6 | element 8 |
| 13 | -96.53 | 0.821 | air |  |
| 14 | 4517.619 | 11.09 | 1.58913 / 61.1 | element 9 |
| 15 | -227.13 | 0.411 | air |  |
| 16 | 636.648 | 8.625 | 1.56384 / 60.7 | element 10 |
| 17 | -817.92 | 158.852 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -0.57 | 9.9719E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
