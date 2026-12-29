# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65

- lens: US5283693A/embodiment-22
- source: US5283693A
- example: Embodiment 22, in text.md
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
elements and 5 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.65. The table gives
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
| 1 | 36 | 4.6 | not given | 23.505 | 52.884498 |
| 2 | 49.5 | 5.2 | not given | 12.503 | 64.839682 |
| 3 | 68 | 5.65 | not given | 4.5 | 81.264984 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.347 | 1.5 | 1.7425 / 52.47 | element 1, asphere |
| 2 | 17.085 | 5.796 | air |  |
| 3 | -50.196 | 4.189 | 1.75 / 25.14 | element 2, asphere |
| 4 | -33.112 | d4 | air | asphere |
| 5 | 16.337 | 6.964 | 1.5817 / 69.75 | element 3 |
| 6 | -126.234 | 5.45 | air |  |
| 7 | -20.612 | 5.8 | 1.8335 / 21 | element 4, asphere |
| 8 | -35.37 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.7891E-05 | -1.1037E-07 | 3.8097E-09 | -3.3295E-11 | 1.8005E-13 |
| 3 | 0 | -1.1502E-04 | -4.6524E-07 | -4.957E-09 | -7.5549E-11 | -5.7006E-13 |
| 4 | 0 | -9.0313E-05 | -1.5729E-07 | -4.2148E-09 | 1.7514E-12 | -6.2122E-14 |
| 7 | 0 | 3.224E-05 | 2.4784E-07 | -8.7517E-10 | 1.1275E-12 | 4.71E-15 |
| 8 | 0 | 6.0991E-05 | 2.3001E-07 | 1.4152E-09 | -1.9258E-12 | 7.411E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 22 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 22 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
