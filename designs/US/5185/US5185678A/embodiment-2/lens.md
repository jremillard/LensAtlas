# Zoom lens, 18 elements, 36 to 195 mm, f/4.1 to 5.8

- lens: US5185678A/embodiment-2
- source: US5185678A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 195
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact high ratio zoom lens
system". It has 18 elements and one aspheric surface. The focal length is 36 to 195 mm at f/4.1 to
5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d23 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | not given | 0.55 | 20.201 | 5.3 | 2 | 41.719176 |
| 2 | 80 | 5.5 | not given | 20.852 | 11.632 | 2 | 5.3 | 51.28637 |
| 3 | 195 | 5.8 | not given | 37.029 | 2 | 1.5 | 5.8 | 62.91311 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.463 | 2 | 1.84666 / 23.82 | element 1 |
| 2 | 51.495 | 8 | 1.58913 / 61.11 | element 2 |
| 3 | 536.311 | 0.15 | air |  |
| 4 | 45.631 | 6.5 | 1.5168 / 64.2 | element 3 |
| 5 | 177.943 | d5 | air |  |
| 6 | 76.313 | 1.2 | 1.85 / 40.04 | element 4 |
| 7 | 17 | 5.2 | air |  |
| 8 | -178.894 | 2.5 | 1.80518 / 25.43 | element 5 |
| 9 | -35 | 1.2 | 1.7725 / 49.77 | element 6 |
| 10 | 46.085 | 1.5 | air |  |
| 11 | 24.826 | 3 | 1.76182 / 26.55 | element 7 |
| 12 | -303.936 | 2.3 | air |  |
| 13 | -30.895 | 1.2 | 1.7545 / 51.57 | element 8 |
| 14 | 112.326 | d14 | air |  |
| 15 | infinity | 1.25 | air | stop |
| 16 | 40.665 | 2.5 | 1.5168 / 64.2 | element 9 |
| 17 | 610.571 | 0.1 | air |  |
| 18 | 39.382 | 3 | 1.51823 / 58.96 | element 10 |
| 19 | -126.133 | 0.15 | air |  |
| 20 | 49.872 | 2.8 | 1.5168 / 64.2 | element 11 |
| 21 | -96.818 | 2.5 | air |  |
| 22 | -31.491 | 1.2 | 1.84666 / 23.82 | element 12 |
| 23 | -430.697 | d23 | air |  |
| 24 | 48.45 | 2.8 | 1.51823 / 58.96 | element 13 |
| 25 | -51.722 | 0.15 | air |  |
| 26 | 90.679 | 3 | 1.51823 / 58.96 | element 14 |
| 27 | -40.658 | 3.75 | air |  |
| 28 | -85 | 0.035 | 1.5179 / 52.31 | element 15, asphere |
| 29 | -80 | 1.4 | 1.85 / 40.04 | element 16 |
| 30 | 28.212 | 1.2 | air |  |
| 31 | 45.371 | 3 | 1.67339 / 29.25 | element 17 |
| 32 | -213.74 | d32 | air |  |
| 33 | -47.33 | 1.88 | 1.67 / 57.07 | element 18 |
| 34 | -293.932 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 28 | 0 | -4.4923E-05 | 6.4353E-08 | -3.3889E-09 | 4.6696E-11 | -2.341E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 80 | mm | 0.32 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
