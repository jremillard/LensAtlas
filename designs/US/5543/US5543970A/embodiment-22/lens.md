# Zoom lens, 9 elements, 52.5 to 9.24 mm, f/2.3 to 1.63

- lens: US5543970A/embodiment-22
- source: US5543970A
- example: Embodiment 22, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.24
- f_number: 2.3 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
and one aspheric surface. The focal length is 52.5 to 9.24 mm at f/2.3 to 1.63. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.3 | not given | 26.193 | 1.5 | 6 | 6 | 9.100369 |
| 2 | 20 | 1.63 | not given | 12.197 | 15.497 | 2.359 | 9.641 | 9.102028 |
| 3 | 9.24 | 1.63 | not given | 1 | 26.693 | 5.403 | 6.597 | 9.102914 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.196 | 1.4 | 1.84666 / 23.82 | element 1 |
| 2 | 21.038 | 1.3 | air |  |
| 3 | 22.834 | 4.9 | 1.713 / 53.93 | element 2 |
| 4 | -248.856 | d4 | air |  |
| 5 | 68.211 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 14.779 | 2.5 | air |  |
| 7 | -19.082 | 1 | 1.713 / 53.93 | element 4 |
| 8 | 21.413 | 2.3 | 1.84666 / 23.82 | element 5 |
| 9 | 275.205 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 12.851 | 4.7 | 1.7725 / 49.77 | element 6, asphere |
| 12 | -209.779 | 2.3 | air |  |
| 13 | -36.096 | 2 | 1.80518 / 25.43 | element 7 |
| 14 | 13.903 | 1.7 | air |  |
| 15 | -448.189 | 3 | 1.7425 / 52.47 | element 8 |
| 16 | -23.591 | 0.1 | air |  |
| 17 | 25.941 | 3 | 1.7425 / 52.47 | element 9 |
| 18 | -53.27 | d18 | air |  |
| 19 | infinity | 4 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -3.9274E-05 | 3.5298E-08 | -1.1829E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 22 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Embodiment 22 in text.md |
| f_3 | focal length | position 3 | 9.24 | mm | 0.037 | printed | lens table of Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
