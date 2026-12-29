# Zoom lens, 7 elements, 40.1 to 5.3 mm

- lens: US5268793A/embodiment-2
- source: US5268793A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.1 to 5.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and 3 aspheric surfaces. The focal length is 40.1 to 5.3 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40.1 | not given | not given | 23.569 | 1.4 | 6.5 | 1.7 | 4.210186 |
| 2 | 25 | not given | not given | 19.277 | 5.693 | 3.601 | 4.599 | 4.210356 |
| 3 | 5.3 | not given | not given | 1.2 | 23.769 | 4.368 | 3.832 | 4.210678 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.475 | 1.2 | 1.8335 / 21 | element 1 |
| 2 | 16.503 | 1 | air |  |
| 3 | 17.905 | 3.9 | 1.7725 / 49.77 | element 2 |
| 4 | 622.688 | d4 | air |  |
| 5 | -71.138 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 6.489 | 2.4 | air |  |
| 7 | 18.772 | 1.9 | 1.8335 / 21 | element 4, asphere |
| 8 | 42.748 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 18.243 | 3.1 | 1.7725 / 49.77 | element 5, asphere |
| 11 | 147.617 | 3 | air |  |
| 12 | 25.679 | 1.1 | 1.8335 / 21 | element 6 |
| 13 | 9.418 | 1.5 | air |  |
| 14 | 16.625 | 3.3 | 1.713 / 53.93 | element 7 |
| 15 | -11.38 | d15 | air | asphere |
| 16 | infinity | 4.84 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.6 | air |  |
| 18 | infinity | 0.59 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.9461E-04 | 9.3836E-06 | -3.6989E-07 | 9.5343E-09 |
| 10 | 0 | -1.3143E-04 | -2.3601E-06 | 8.3517E-08 | -2.3775E-09 |
| 15 | 0 | 1.16E-05 | -8.241E-07 | -1.4039E-08 | -2.0159E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.1 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 5.3 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
