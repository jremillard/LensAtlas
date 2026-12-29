# Zoom lens, 8 elements, 52.5 to 9.25 mm, f/2.34 to 1.63

- lens: US5543970A/embodiment-16
- source: US5543970A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.25
- f_number: 2.34 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 3 aspheric surfaces. The focal length is 52.5 to 9.25 mm at f/2.34 to 1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.34 | not given | 26.846 | 1.5 | 6 | 6 | 10.349394 |
| 2 | 20 | 1.63 | not given | 12.599 | 15.747 | 2.557 | 9.443 | 10.349885 |
| 3 | 9.25 | 1.63 | not given | 1 | 27.346 | 5.679 | 6.321 | 10.349903 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.087 | 1.4 | 1.84666 / 23.82 | element 1 |
| 2 | 21.366 | 1.5 | air |  |
| 3 | 23.552 | 4.9 | 1.713 / 53.93 | element 2 |
| 4 | -162.167 | d4 | air |  |
| 5 | 66.096 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 13.539 | 2.5 | air | asphere |
| 7 | -17.192 | 1 | 1.7425 / 52.47 | element 4 |
| 8 | 26.401 | 2.3 | 1.84666 / 23.82 | element 5 |
| 9 | -88.943 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 14.459 | 4.5 | 1.7725 / 49.77 | element 6, asphere |
| 12 | 285.252 | 4 | air |  |
| 13 | -30.961 | 1.5 | 1.84666 / 23.82 | element 7 |
| 14 | 24.495 | 1.6 | air |  |
| 15 | 27.528 | 4.5 | 1.713 / 53.93 | element 8, asphere |
| 16 | -15.948 | d16 | air |  |
| 17 | infinity | 4 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -1.9527E-05 | -1.0374E-07 | 1.1782E-08 |
| 11 | 0 | -2.1619E-05 | -4.3525E-08 | -8.2218E-10 |
| 15 | 0 | -1.1658E-04 | 1.4494E-07 | 7.5439E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
