# Zoom lens, 4 elements, 28.8 to 68 mm, f/4.6 to 5.65

- lens: US5283693A/embodiment-15
- source: US5283693A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68
- f_number: 4.6 to 5.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 4
elements and 6 aspheric surfaces. The focal length is 28.8 to 68 mm at f/4.6 to 5.65. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 28.8 | 4.6 | not given | 29.539 | 44.337724 |
| 2 | 44.2 | 5.2 | not given | 14.374 | 58.012251 |
| 3 | 68 | 5.65 | not given | 4.5 | 79.03503 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.901 | 1.518 | 1.7425 / 52.47 | element 1, asphere |
| 2 | 15.946 | 5.827 | air |  |
| 3 | 46.922 | 4.212 | 1.75 / 25.14 | element 2, asphere |
| 4 | 249.931 | d4 | air | asphere |
| 5 | 18.821 | 6.974 | 1.5817 / 69.75 | element 3, asphere |
| 6 | -48.147 | 5.456 | air |  |
| 7 | -28.38 | 5.821 | 1.8335 / 21 | element 4, asphere |
| 8 | -63.341 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.3276E-05 | -1.9694E-07 | 1.526E-09 | -5.8766E-12 | 1.2668E-13 |
| 3 | 0 | -8.4991E-05 | -5.315E-08 | -1.3513E-09 | -1.6397E-11 | -4.1724E-14 |
| 4 | 0 | -8.0574E-05 | 6.7922E-08 | -3.316E-09 | 4.6362E-12 | 1.9192E-14 |
| 5 | 0 | -1.9862E-05 | 1.6795E-08 | -1.7729E-09 | 1.3814E-11 | -4.3712E-14 |
| 7 | 0 | 9.3072E-05 | 1.3889E-07 | -7.1039E-10 | 1.2866E-12 | -5.9931E-14 |
| 8 | 0 | 1.0078E-04 | 2.2393E-07 | 1.451E-09 | -3.0917E-12 | -9.2735E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 44.2 | mm | 0.177 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
