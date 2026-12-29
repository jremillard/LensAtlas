# Zoom lens, 6 elements, 29 to 56 mm, f/3.62 to 6.01

- lens: US5644434A/embodiment-1
- source: US5644434A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 56
- f_number: 3.62 to 6.01
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolata Co. Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 29 to 56 mm at f/3.62 to 6.01. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.62 | not given | 18 | 12.829 | 9.650771 |
| 2 | 40 | 4.72 | not given | 11.696 | 7.834 | 21.100931 |
| 3 | 56 | 6.01 | not given | 1.653 | 4.911 | 33.577804 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -388.291 | 1 | 1.52584 / 52.06 | element 1 |
| 2 | 22.872 | 0.5 | air |  |
| 3 | 24.528 | 3.5 | 1.805 / 40.97 | element 2 |
| 4 | 41.358 | d4 | air |  |
| 5 | 19.296 | 2.45 | 1.7985 / 22.6 | element 3, asphere |
| 6 | 13.855 | 3 | air | asphere |
| 7 | 39.306 | 3.8 | 1.51728 / 69.43 | element 4 |
| 8 | -11.637 | d8 | air |  |
| 9 | -65.28 | 3.35 | 1.5251 / 56.38 | element 5, asphere |
| 10 | -23.492 | 4.45 | air |  |
| 11 | -12.977 | 1 | 1.63854 / 55.62 | element 6 |
| 12 | 1784.089 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -3.4056E-04 | 0 | -1.9147E-06 | 0 | -9.0488E-09 | 0 |
| 6 | 0 | 0 | -2.9546E-04 | 0 | -1.5539E-06 | 0 | 1.2951E-08 | 0 |
| 9 | 0 | 5.5964E-05 | 2.8487E-05 | -2.3841E-06 | -2.764E-07 | -5.0073E-08 | 2.6638E-08 | -2.3884E-09 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 5 | -2.8594E-11 | 0 | 0 |
| 6 | 1.153E-10 | 0 | 0 |
| 9 | 5.4324E-12 | -1.4502E-12 | 7.8652E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 56 | mm | 0.224 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
