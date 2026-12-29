# Zoom lens, 8 elements, 52.4 to 9.25 mm, f/2.16 to 1.63

- lens: US5543970A/embodiment-12
- source: US5543970A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.4 to 9.25
- f_number: 2.16 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 52.4 to 9.25 mm at f/2.16 to 1.63. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.4 | 2.16 | not given | 28.686 | 3 | 5.8 | 5 | 7.539885 |
| 2 | 16 | 1.63 | not given | 10.817 | 20.869 | 3.737 | 7.063 | 7.539659 |
| 3 | 9.25 | 1.63 | not given | 2.001 | 29.686 | 5.715 | 5.085 | 7.53984 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.859 | 1.5 | 1.84666 / 23.82 | element 1 |
| 2 | 20.315 | 1.4 | air |  |
| 3 | 21.694 | 5.3 | 1.713 / 53.93 | element 2 |
| 4 | 18853.695 | d4 | air |  |
| 5 | -49.866 | 1.1 | 1.7725 / 49.77 | element 3 |
| 6 | 8.688 | 2.5 | air | asphere |
| 7 | 13.913 | 3.4 | 1.84666 / 23.82 | element 4 |
| 8 | 24.536 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 33.956 | 2.8 | 1.713 / 53.93 | element 5 |
| 11 | -81.878 | 0.1 | air |  |
| 12 | 12.759 | 4 | 1.7725 / 49.77 | element 6 |
| 13 | 57.935 | 0.7 | air |  |
| 14 | -222.389 | 3.2 | 1.80518 / 25.43 | element 7 |
| 15 | 9.752 | 1.5 | air |  |
| 16 | 22.195 | 3 | 1.7725 / 49.77 | element 8 |
| 17 | -36.519 | d17 | air | asphere |
| 18 | infinity | 5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -1.4724E-04 | 3.9708E-07 | -4.094E-08 |
| 17 | 0 | 6.6529E-06 | 4.7942E-08 | -1.2138E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.4 | mm | 0.21 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
