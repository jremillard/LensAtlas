# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 6.8

- lens: US5283693A/embodiment-3
- source: US5283693A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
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
elements and 5 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 6.8. The table gives 3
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
| 1 | 36 | 4.6 | not given | 21.313 | 44.390752 |
| 2 | 50 | 5.6 | not given | 10.618 | 54.573598 |
| 3 | 68 | 6.8 | not given | 3.33 | 67.681468 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 233.081 | 1.2 | 1.6779 / 53.38 | element 1 |
| 2 | 14.06 | 3.8 | air | asphere |
| 3 | 34.217 | 3.8 | 1.765 / 46.25 | element 2 |
| 4 | 234.668 | d4 | air | asphere |
| 5 | 14.891 | 5.6 | 1.5255 / 71.59 | element 3, asphere |
| 6 | -219.341 | 6 | air |  |
| 7 | 87.599 | 3 | 1.8335 / 21 | element 4, asphere |
| 8 | 40.213 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.5867 | -2.1535E-05 | 1.1377E-07 | -3.2504E-09 |
| 4 | 0.3302 | -2.983E-05 | -7.3532E-08 | -6.624E-10 |
| 5 | 0.2008 | -2.1137E-05 | 1.0029E-07 | -1.5924E-09 |
| 7 | -0.01807 | 1.2837E-05 | -4.4904E-07 | -2.6534E-09 |
| 8 | 0.0358 | 7.4414E-05 | -1.2907E-07 | -2.0313E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
