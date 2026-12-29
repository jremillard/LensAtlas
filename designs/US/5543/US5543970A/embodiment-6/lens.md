# Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.22 to 1.63

- lens: US5543970A/embodiment-6
- source: US5543970A
- example: Embodiment 6, in text.md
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
| 1 | 52.5 | 2.22 | not given | 29.605 | 1.4 | 5.9 | 5 | 9.384994 |
| 2 | 19 | 1.63 | not given | 14.196 | 16.808 | 3.262 | 7.638 | 9.388214 |
| 3 | 9.25 | 1.63 | not given | 2 | 29.005 | 5.925 | 4.975 | 9.388775 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.302 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 20.312 | 1.4 | air |  |
| 3 | 21.65 | 5.1 | 1.713 / 53.93 | element 2 |
| 4 | 759.255 | d4 | air |  |
| 5 | -89.524 | 1.2 | 1.7725 / 49.77 | element 3 |
| 6 | 8.475 | 3.7 | air |  |
| 7 | 73.654 | 1.9 | 1.84666 / 23.82 | element 4 |
| 8 | -92.584 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 17.203 | 4.5 | 1.7725 / 49.77 | element 5 |
| 11 | -68.86 | 5.8 | air | asphere |
| 12 | -30.119 | 1.3 | 1.84666 / 23.82 | element 6 |
| 13 | 17.686 | 1.6 | air | asphere |
| 14 | 21.977 | 4.8 | 1.713 / 53.93 | element 7 |
| 15 | -16.65 | d15 | air |  |
| 16 | infinity | 5 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.1191E-04 | 5.1106E-08 | -2.2458E-08 |
| 11 | 0 | 2.4628E-05 | 3.5278E-08 | -1.5477E-10 |
| 13 | 0 | 9.3491E-05 | 2.4719E-09 | -2.4013E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
