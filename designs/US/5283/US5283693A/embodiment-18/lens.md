# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65

- lens: US5283693A/embodiment-18
- source: US5283693A
- example: Embodiment 18, in text.md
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
| 1 | 36 | 4.6 | not given | 20.252 | 48.346166 |
| 2 | 49.5 | 5.2 | not given | 11.133 | 59.316327 |
| 3 | 68 | 5.65 | not given | 4.5 | 74.383616 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.991 | 1.5 | 1.765 / 46.25 | element 1 |
| 2 | 14.444 | 4.825 | air |  |
| 3 | 55.705 | 3.5 | 1.7552 / 27.51 | element 2, asphere |
| 4 | -1144.125 | d4 | air | asphere |
| 5 | 14.411 | 6 | 1.5817 / 69.75 | element 3, asphere |
| 6 | -170.676 | 3.875 | air |  |
| 7 | -52.669 | 4.1 | 1.84666 / 23.82 | element 4, asphere |
| 8 | 1243.441 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -4.2871E-05 | -2.8012E-07 | 9.156E-10 | -3.257E-11 | -5.8439E-14 |
| 4 | 0 | -7.0652E-05 | 9.3125E-08 | -7.8474E-09 | 5.9428E-11 | -2.6648E-13 |
| 5 | 0 | -1.1756E-05 | 6.0328E-08 | -5.5423E-10 | -2.0385E-12 | 8.0285E-14 |
| 7 | 0 | 5.9648E-05 | -1.5359E-08 | -3.2229E-09 | -8.7921E-12 | -3.2969E-13 |
| 8 | 0 | 1.2623E-04 | 3.2165E-07 | 1.6974E-09 | -1.8043E-11 | -4.0599E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
