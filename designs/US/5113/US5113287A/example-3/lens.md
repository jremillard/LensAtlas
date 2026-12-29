# Zoom lens, 8 elements, 39 to 88 mm, f/3.1 to 7

- lens: US5113287A/example-3
- source: US5113287A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 88
- f_number: 3.1 to 7
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens with positive power front
lens group and negative power rear lens group". It has 8 elements and one aspheric surface. The
focal length is 39 to 88 mm at f/3.1 to 7, with a half field of 29 degrees. The table gives 2
positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39 | 3.1 | 29 | 14.35 | 7.770224 |
| 2 | 88 | 7 | not given | 3.94 | 51.740798 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.59 | 2.69 | 1.68893 / 31.1 | element 1 |
| 2 | 58.65 | 2.21 | air |  |
| 3 | -19.46 | 3.08 | 1.834 / 37.2 | element 2 |
| 4 | 17.01 | 3.68 | 1.51633 / 64.1 | element 3 |
| 5 | -31.2 | 0.5 | air |  |
| 6 | 62.43 | 3.69 | 1.58913 / 61.2 | element 4 |
| 7 | -26.28 | 0.15 | air |  |
| 8 | -219.02 | 2.27 | 1.58913 / 61.2 | element 5 |
| 9 | -26.16 | d9 | air |  |
| 10 | -33.09 | 2.59 | 1.68893 / 31.1 | element 6 |
| 11 | -19.4 | 3.79 | air | asphere |
| 12 | -16.53 | 1.3 | 1.713 / 53.8 | element 7 |
| 13 | -52.3 | 2.95 | air |  |
| 14 | -19.59 | 1.3 | 1.62299 / 58.2 | element 8 |
| 15 | -106.41 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -4.37E-06 | 3.67E-08 | -1.16E-09 | 8.25E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 88 | mm | 0.352 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
