# Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6

- lens: US5446592A/embodiment-7
- source: US5446592A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.6. The table gives 3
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
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 22.944 | 44.915891 |
| 2 | 50 | 5.2 | not given | 12.029 | 55.761652 |
| 3 | 68 | 5.6 | not given | 4.6 | 69.703574 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.581 | 0.955 | 1.744 / 44.93 | element 1 |
| 2 | 13.551 | 4.9 | air |  |
| 3 | 28.369 | 3.11 | 1.5834 / 30.23 | element 2 |
| 4 | 138.287 | d4 | air | asphere |
| 5 | 13.535 | 5.9 | 1.5168 / 64.2 | element 3, asphere |
| 6 | -164.533 | 4.4 | air |  |
| 7 | -51.978 | 3.459 | 1.84666 / 23.82 | element 4, asphere |
| 8 | 202.885 | 2 | air | asphere |
| 9 | 43.901 | 2 | 1.5168 / 64.2 | element 5 |
| 10 | 73.585 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -0.02323 | -3.1833E-05 | 1.1552E-07 | -3.8664E-09 | 2.3753E-11 | -2.1E-14 |
| 5 | 0.1687 | -2.605E-05 | -7.3075E-09 | -2.1403E-09 | 1.1257E-11 | -2.1E-14 |
| 7 | 0.0098 | 9.5703E-05 | 1.1262E-07 | -8.2765E-09 | -3.1146E-11 | -2.1E-14 |
| 8 | -0.05257 | 1.553E-04 | 5.1579E-07 | 1.0239E-08 | -5.5151E-10 | 5E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
