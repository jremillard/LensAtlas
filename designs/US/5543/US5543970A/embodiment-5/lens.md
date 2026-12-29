# Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.22 to 1.63

- lens: US5543970A/embodiment-5
- source: US5543970A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.25
- f_number: 2.22 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and 3 aspheric surfaces. The focal length is 52.5 to 9.25 mm at f/2.22 to 1.63. The table gives 3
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
| 1 | 52.5 | 2.22 | not given | 29.718 | 1.4 | 5.9 | 5 | 8.638984 |
| 2 | 19 | 1.63 | not given | 14.232 | 16.886 | 2.845 | 8.055 | 8.642253 |
| 3 | 9.25 | 1.63 | not given | 2 | 29.118 | 5.389 | 5.511 | 8.642355 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.183 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 20.331 | 1.4 | air |  |
| 3 | 21.715 | 5.1 | 1.713 / 53.93 | element 2 |
| 4 | 811.155 | d4 | air |  |
| 5 | -77.17 | 1.2 | 1.7725 / 49.77 | element 3 |
| 6 | 8.605 | 3.7 | air |  |
| 7 | 80.775 | 1.9 | 1.84666 / 23.82 | element 4 |
| 8 | -81.441 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 17.539 | 4.4 | 1.7725 / 49.77 | element 5 |
| 11 | -54.179 | 5.3 | air | asphere |
| 12 | -28 | 1.9 | 1.84666 / 23.82 | element 6 |
| 13 | 18.529 | 1.9 | air |  |
| 14 | 20.769 | 4.8 | 1.713 / 53.93 | element 7 |
| 15 | -18.169 | d15 | air | asphere |
| 16 | infinity | 5 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.1066E-04 | 4.4095E-08 | -2.1307E-08 |
| 11 | 0 | 4.1741E-05 | -2.0002E-07 | 7.9117E-10 |
| 15 | 0 | 5.0386E-05 | 3.4063E-07 | -1.3662E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
