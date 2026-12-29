# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65

- lens: US5283693A/embodiment-16
- source: US5283693A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 4
elements and 6 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.65. The table gives
3 positions.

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
| 1 | 36 | 4.6 | not given | 22.594 | 50.784238 |
| 2 | 49.5 | 5.2 | not given | 12.119 | 62.353439 |
| 3 | 68 | 5.65 | not given | 4.5 | 78.248633 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -186.052 | 1.5 | 1.7425 / 52.47 | element 1, asphere |
| 2 | 21.088 | 5.796 | air |  |
| 3 | 171.033 | 4.189 | 1.75 / 25.14 | element 2, asphere |
| 4 | -109.118 | d4 | air | asphere |
| 5 | 19.888 | 6.964 | 1.5817 / 69.75 | element 3, asphere |
| 6 | -52.105 | 5.45 | air |  |
| 7 | -41.818 | 5.8 | 1.8335 / 21 | element 4, asphere |
| 8 | -151.715 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.8718E-05 | -2.1571E-07 | 3.23E-09 | -2.4342E-11 | 9.1443E-14 |
| 3 | 0 | -1.1608E-04 | -2.206E-07 | -2.8709E-09 | -2.6145E-11 | 2.7273E-14 |
| 4 | 0 | -9.188E-05 | -4.4775E-08 | -2.7018E-09 | -2.5778E-12 | 9.8691E-14 |
| 5 | 0 | -2.0259E-05 | 4.0394E-08 | -1.8199E-09 | 1.3093E-11 | -2.9344E-14 |
| 7 | 0 | 7.7628E-05 | 1.3437E-07 | -1.1352E-09 | -8.1338E-13 | 2.8776E-14 |
| 8 | 0 | 9.1946E-05 | 2.4172E-07 | 2.1566E-10 | -4.2081E-12 | 2.7705E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
