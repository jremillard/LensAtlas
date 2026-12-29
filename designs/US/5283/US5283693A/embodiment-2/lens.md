# Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 6.8

- lens: US5283693A/embodiment-2
- source: US5283693A
- example: Embodiment 2, in text.md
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

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 14.397 | 51.037334 |
| 2 | 50 | 5.6 | not given | 7.753 | 64.061113 |
| 3 | 68 | 6.8 | not given | 3.23 | 80.808303 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.193 | 1.2 | 1.67 / 57.07 | element 1 |
| 2 | 12.302 | 6.2 | air |  |
| 3 | 28.408 | 3.8 | 1.834 / 37.05 | element 2 |
| 4 | 43.479 | d4 | air | asphere |
| 5 | 19.096 | 5.5 | 1.5817 / 69.75 | element 3, asphere |
| 6 | -43.042 | 4.5 | air | asphere |
| 7 | -1174.453 | 3.5 | 1.8335 / 21 | element 4, asphere |
| 8 | 78.899 | d8 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -2.4751E-05 | 7.16E-09 | -8.4637E-10 |
| 5 | 0 | -6.3349E-05 | -3.2364E-07 | -1.1035E-08 |
| 6 | 0 | -6.7323E-05 | -7.6224E-07 | -1.8025E-09 |
| 7 | 0 | 7.4134E-05 | -8.0597E-07 | 9.495E-09 |
| 8 | 0 | 1.3887E-04 | -2.1954E-07 | 5.5614E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
