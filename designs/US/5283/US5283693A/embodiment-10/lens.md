# Zoom lens, 5 elements, 28.8 to 68 mm, f/4.6 to 5.6

- lens: US5283693A/embodiment-10
- source: US5283693A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68
- f_number: 4.6 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 5
elements and 7 aspheric surfaces. The focal length is 28.8 to 68 mm at f/4.6 to 5.6. The table gives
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

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 28.8 | 4.6 | not given | 39.55 | 53.067943 |
| 2 | 44.3 | 5.2 | not given | 17.688 | 67.30851 |
| 3 | 68 | 5.6 | not given | 3.5 | 89.129257 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.476 | 1.459 | 1.7885 / 45.68 | element 1, asphere |
| 2 | 15.259 | 6.074 | air | asphere |
| 3 | 34.345 | 4.906 | 1.70055 / 30.11 | element 2 |
| 4 | 428.888 | d4 | air | asphere |
| 5 | 20.364 | 5.353 | 1.58913 / 61.11 | element 3, asphere |
| 6 | -4030.47 | 5.668 | air |  |
| 7 | -65.568 | 3.056 | 1.84666 / 23.82 | element 4, asphere |
| 8 | 113.811 | 3.017 | air | asphere |
| 9 | -37.508 | 2.812 | 1.5168 / 64.2 | element 5, asphere |
| 10 | -17.384 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 5.8892E-06 | 4.8505E-08 | -3.8701E-10 | 6.5002E-13 | -2.2233E-16 |
| 2 | 0 | -9.4516E-06 | 3.9665E-08 | -2.151E-11 | -1.2936E-12 | -1.3875E-14 |
| 4 | 0 | -7.8692E-06 | -2.2629E-09 | -7.7105E-10 | 4.1977E-12 | -8.4804E-15 |
| 5 | 0 | -2.1705E-07 | -8.3224E-09 | -1.1419E-10 | -5.6839E-13 | 6.6732E-15 |
| 7 | 0 | -9.7076E-06 | -4.616E-08 | 2.6689E-10 | -1.5883E-12 | 3.5263E-15 |
| 8 | 0 | 1.9211E-05 | -3.5547E-08 | -7.5079E-10 | -2.3221E-12 | 6.0653E-14 |
| 9 | 0 | -8.1788E-06 | -6.7632E-08 | -1.0159E-09 | 4.2857E-13 | 2.3794E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 44.3 | mm | 0.177 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
