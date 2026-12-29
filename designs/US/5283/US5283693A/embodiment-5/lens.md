# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 6.8

- lens: US5283693A/embodiment-5
- source: US5283693A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 6.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 6.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 17.516 | 47.031075 |
| 2 | 50 | 5.6 | not given | 9.117 | 58.696817 |
| 3 | 68 | 6.8 | not given | 3.401 | 73.693008 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.735 | 1.053 | 1.7856 / 42.81 | element 1, asphere |
| 2 | 12.961 | 4.981 | air | asphere |
| 3 | 34.298 | 3.212 | 1.5834 / 30.23 | element 2, asphere |
| 4 | -789.341 | d4 | air | asphere |
| 5 | 11.984 | 5.74 | 1.51728 / 69.43 | element 3, asphere |
| 6 | -62.338 | 4.287 | air | asphere |
| 7 | -20.125 | 3.539 | 1.7557 / 27.21 | element 4, asphere |
| 8 | -65.187 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.0746 | -1.2025E-05 | 5.2533E-08 | -3.2581E-11 |
| 2 | 0 | -1.4468E-05 | 8.7723E-08 | 7.8426E-10 |
| 3 | -0.6684 | -1.196E-05 | 1.4748E-07 | 6.0246E-10 |
| 4 | -0.04415 | -5.1352E-05 | 1.3347E-07 | -1.3437E-09 |
| 5 | 0.2368 | -2.2771E-05 | 3.6746E-08 | -1.2825E-09 |
| 6 | -2.3009 | 3.0913E-05 | 4.5464E-08 | -6.8843E-10 |
| 7 | 1.6965 | 1.5665E-04 | -5.4318E-07 | -1.7532E-08 |
| 8 | -1.2197 | 1.9799E-04 | 3.2779E-07 | -5.7687E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
