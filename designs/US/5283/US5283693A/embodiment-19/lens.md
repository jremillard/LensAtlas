# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65

- lens: US5283693A/embodiment-19
- source: US5283693A
- example: Embodiment 19, in text.md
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
| 1 | 36 | 4.6 | not given | 20.444 | 48.973329 |
| 2 | 49.5 | 5.2 | not given | 11.213 | 60.089863 |
| 3 | 68 | 5.65 | not given | 4.5 | 75.360353 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 374.883 | 1.5 | 1.765 / 46.25 | element 1, asphere |
| 2 | 15.931 | 4.82 | air |  |
| 3 | 49.274 | 3.5 | 1.7552 / 27.51 | element 2, asphere |
| 4 | -797.518 | d4 | air | asphere |
| 5 | 14.464 | 6 | 1.5817 / 69.75 | element 3, asphere |
| 6 | -154.229 | 3.875 | air |  |
| 7 | -50.223 | 4.1 | 1.84666 / 23.82 | element 4, asphere |
| 8 | 1197.246 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.3135E-05 | -3.1649E-07 | 4.6995E-09 | -4.044E-11 | 1.6837E-13 |
| 3 | 0 | -7.6344E-05 | -7.4743E-09 | -1.8663E-09 | -4.4834E-11 | -2.1649E-14 |
| 4 | 0 | -8.1669E-05 | 1.5968E-07 | -8.0019E-09 | 5.277E-11 | -3.1965E-13 |
| 5 | 0 | -1.335E-05 | 1.5695E-08 | -4.0814E-10 | -6.5147E-13 | 4.2739E-14 |
| 7 | 0 | 7.8622E-05 | -6.4899E-08 | -2.9624E-09 | 2.7108E-12 | -2.8266E-13 |
| 8 | 0 | 1.421E-04 | 2.8449E-07 | 2.4053E-09 | -1.4097E-11 | -3.7986E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
