# Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.25 to 1.63

- lens: US5543970A/embodiment-15
- source: US5543970A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.25
- f_number: 2.25 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and 4 aspheric surfaces. The focal length is 52.5 to 9.25 mm at f/2.25 to 1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.25 | not given | 27.94 | 2.9 | 6.1 | 5 | 7.791978 |
| 2 | 19 | 1.63 | not given | 13.286 | 17.554 | 2.456 | 8.644 | 7.791249 |
| 3 | 9.25 | 1.63 | not given | 2 | 28.84 | 5.108 | 5.992 | 7.790453 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.622 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 19.779 | 1.4 | air |  |
| 3 | 21.854 | 5.3 | 1.713 / 53.93 | element 2, asphere |
| 4 | -326.475 | d4 | air |  |
| 5 | -35.938 | 1.1 | 1.7725 / 49.77 | element 3 |
| 6 | 8.681 | 2.1 | air | asphere |
| 7 | 14.632 | 3 | 1.84666 / 23.82 | element 4 |
| 8 | 30.822 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 15.467 | 4.5 | 1.7725 / 49.77 | element 5, asphere |
| 11 | -73.721 | 5.3 | air |  |
| 12 | -19.802 | 2.5 | 1.84666 / 23.82 | element 6 |
| 13 | 22.058 | 1.8 | air |  |
| 14 | 23.352 | 4.3 | 1.713 / 53.93 | element 7, asphere |
| 15 | -15.097 | d15 | air |  |
| 16 | infinity | 5 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.5437E-07 | -2.4898E-10 | 2.8161E-11 |
| 6 | 0 | -1.988E-04 | 3.5981E-07 | -4.3102E-08 |
| 10 | 0 | -1.4843E-05 | -1.7778E-07 | 4.4457E-10 |
| 14 | 0 | -1.2716E-04 | 3.1969E-07 | 5.0205E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
