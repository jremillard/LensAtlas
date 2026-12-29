# Zoom lens, 8 elements, 52.5 to 9.24 mm, f/2.11 to 1.63

- lens: US5543970A/embodiment-19
- source: US5543970A
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.24
- f_number: 2.11 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 3 aspheric surfaces. The focal length is 52.5 to 9.24 mm at f/2.11 to 1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.11 | not given | 27.966 | 1.8 | 6 | 6 | 12.084884 |
| 2 | 20 | 1.63 | not given | 13.562 | 16.205 | 3.016 | 8.984 | 12.083712 |
| 3 | 9.24 | 1.63 | not given | 1 | 28.766 | 5.628 | 6.372 | 12.084248 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.687 | 1.4 | 1.84666 / 23.82 | element 1 |
| 2 | 22.721 | 1.5 | air |  |
| 3 | 24.729 | 5.3 | 1.713 / 53.93 | element 2 |
| 4 | -226.376 | d4 | air |  |
| 5 | 32.72 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 15.623 | 2.7 | air |  |
| 7 | -23.49 | 1 | 1.713 / 53.93 | element 4 |
| 8 | 16.429 | 2.7 | 1.84666 / 23.82 | element 5 |
| 9 | 40.108 | d9 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | 45.408 | 2.9 | 1.7425 / 52.47 | element 6 |
| 12 | -56.653 | 6.9 | air | asphere |
| 13 | -125.325 | 5.9 | 1.618 / 63.39 | element 7 |
| 14 | -8.762 | 1.3 | 1.84666 / 23.82 | element 8 |
| 15 | -12.962 | d15 | air | asphere |
| 16 | infinity | 4 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -7.3843E-06 | -1.8456E-07 | 9.591E-09 |
| 12 | 0 | 4.1179E-05 | 1.6649E-07 | -8.2331E-10 |
| 15 | 0 | 2.4259E-05 | -2.0975E-08 | -7.9092E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 9.24 | mm | 0.037 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
