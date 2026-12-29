# Zoom lens, 9 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-18
- source: US5257135A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 9
elements and 9 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.1 to 5.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | not given | 1 | 11.81 | 7 | 41.414498 |
| 2 | 50 | 5.2 | not given | 6.099 | 6.506 | 3 | 51.71702 |
| 3 | 82.5 | 5.8 | not given | 12.334 | 1.5 | 1 | 57.719388 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.675 | 1.2 | 1.84666 / 23.82 | element 1 |
| 2 | 42 | 5 | 1.67 / 57.07 | element 2 |
| 3 | 125.852 | 0.1 | air |  |
| 4 | 26.552 | 5 | 1.6968 / 56.47 | element 3 |
| 5 | 78.114 | d5 | air | asphere |
| 6 | 45 | 1.7 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 10.502 | 6 | air |  |
| 8 | 1009.448 | 2.5 | 1.72 / 54.71 | element 5, asphere |
| 9 | 22.719 | 1.5 | air | asphere |
| 10 | 32.155 | 2.5 | 1.84666 / 23.82 | element 6, asphere |
| 11 | 161.42 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 16.164 | 8 | 1.5168 / 64.2 | element 7, asphere |
| 14 | -13 | 2 | 1.65446 / 33.86 | element 8 |
| 15 | -22.97 | 1.336 | air | asphere |
| 16 | 41.902 | 3.83 | 1.84666 / 23.83 | element 9, asphere |
| 17 | 23.835 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 8.7525E-07 | -1.2522E-09 | 1.7622E-12 |
| 6 | 0 | -6.2897E-06 | 2.8012E-08 | 7.2178E-10 |
| 8 | 0 | -2.7685E-05 | 2.8012E-08 | 7.2178E-10 |
| 9 | 0 | -2.4353E-05 | 3.0564E-08 | 2.8151E-09 |
| 10 | 0 | -1.7878E-05 | 3.0626E-08 | -1.3977E-09 |
| 11 | 0 | -5.0621E-05 | -6.9757E-08 | -2.2206E-09 |
| 13 | 0 | -1.5004E-05 | -1.4956E-07 | -2.1809E-10 |
| 15 | 0 | -3.0893E-05 | 3.5523E-08 | 5.5764E-10 |
| 16 | 0 | -6.3055E-05 | -1.9109E-07 | 2.1114E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
