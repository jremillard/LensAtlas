# Zoom lens, 8 elements, 37.9 to 6.7 mm, f/2.38 to 2.06

- lens: US5543970A/embodiment-47
- source: US5543970A
- example: Embodiment 47, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37.9 to 6.7
- f_number: 2.38 to 2.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 3 aspheric surfaces. The focal length is 37.9 to 6.7 mm at f/2.38 to 2.06. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 37.9 | 2.381 | not given | 17.151 | 1 | 2.5 | 0.4 | 5.5 | 0.135839 |
| 2 | 15 | 2.345 | not given | 9.502 | 8.649 | 2.125 | 2.775 | 3.5 | 0.132805 |
| 3 | 6.7 | 2.06 | not given | 1.5 | 16.651 | 3.204 | 3.696 | 1.5 | 0.131864 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.249 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 12.465 | 0.8 | air |  |
| 3 | 13.272 | 4.5 | 1.72 / 52.14 | element 2 |
| 4 | 390.562 | d4 | air |  |
| 5 | -68.833 | 0.9 | 1.7725 / 49.77 | element 3 |
| 6 | 6.688 | 3 | air |  |
| 7 | -251.74 | 2.5 | 1.8335 / 21 | element 4 |
| 8 | -26.466 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 19.106 | 1.5 | 1.6968 / 56.47 | element 5 |
| 11 | -43.02 | 1.3 | air | asphere |
| 12 | 43.787 | 0.9 | 1.84666 / 23.82 | element 6 |
| 13 | 10.192 | 4 | 1.6968 / 56.47 | element 7 |
| 14 | -8.452 | d14 | air | asphere |
| 15 | 100 | 0.9 | 1.7725 / 49.77 | element 8 |
| 16 | 8.771 | d16 | air |  |
| 17 | infinity | 5.5 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.3572E-04 | -5.7167E-06 | 1.6836E-07 | 9.6707E-11 | -1.7261E-10 |
| 11 | 0 | 4.4923E-04 | 4.1445E-06 | 2.9866E-08 | 5.1784E-09 | 3.7212E-11 |
| 14 | 0 | 1.854E-04 | -3.077E-07 | -1.0566E-07 | -8.8115E-10 | 1.1996E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.9 | mm | 0.152 | printed | lens table of Embodiment 47 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | lens table of Embodiment 47 in text.md |
| f_3 | focal length | position 3 | 6.7 | mm | 0.051 | printed | lens table of Embodiment 47 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
