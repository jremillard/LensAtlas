# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 6.8

- lens: US5283693A/embodiment-1
- source: US5283693A
- example: Embodiment 1, in text.md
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
elements and 4 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 6.8. The table gives 3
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
| 1 | 36 | 4.6 | not given | 16.763 | 45.091191 |
| 2 | 50 | 5.6 | not given | 8.711 | 56.274555 |
| 3 | 68 | 6.8 | not given | 3.23 | 70.653827 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.396 | 0.955 | 1.744 / 44.93 | element 1 |
| 2 | 11.653 | 4.801 | air |  |
| 3 | 25.75 | 3.11 | 1.5834 / 30.23 | element 2 |
| 4 | 83.136 | d4 | air | asphere |
| 5 | 12.431 | 5.638 | 1.5168 / 64.2 | element 3, asphere |
| 6 | -61.232 | 4.299 | air |  |
| 7 | -43.59 | 3.459 | 1.84666 / 23.82 | element 4, asphere |
| 8 | 304.102 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.02323 | -4.696E-05 | 1.897E-07 | -1.0218E-08 | 9.212E-11 | 9.8648E-14 |
| 5 | 0.3064 | -4.4294E-05 | -3.2517E-07 | -6.3065E-10 | -7.4042E-12 | -1.7854E-14 |
| 7 | 0.001 | 9.0729E-05 | -1.4917E-07 | -9.666E-09 | -6.1239E-11 | -2.532E-13 |
| 8 | -0.06101 | 1.7872E-04 | 4.1747E-07 | 8.2935E-09 | -5.523E-10 | 9.684E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
