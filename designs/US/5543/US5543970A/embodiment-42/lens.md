# Zoom lens, 7 elements, 37.9 to 6.7 mm, f/2.12 to 1.83

- lens: US5543970A/embodiment-42
- source: US5543970A
- example: Embodiment 42, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37.9 to 6.7
- f_number: 2.12 to 1.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 7 elements
and 3 aspheric surfaces. The focal length is 37.9 to 6.7 mm at f/2.12 to 1.83. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 37.9 | 2.121 | not given | 20.455 | 1.65 | 5.7 | 3.75 | 3.090796 |
| 2 | 18 | 2.081 | not given | 12.014 | 10.091 | 2.33 | 7.12 | 3.089406 |
| 3 | 6.7 | 1.83 | not given | 1 | 21.105 | 4.369 | 5.081 | 3.088692 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.634 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 14.839 | 1 | air |  |
| 3 | 16.057 | 4.3 | 1.6968 / 56.47 | element 2 |
| 4 | 453.93 | d4 | air |  |
| 5 | -65.462 | 1 | 1.7545 / 51.57 | element 3 |
| 6 | 6.393 | 2.25 | air |  |
| 7 | 19.739 | 1.925 | 1.84666 / 23.82 | element 4 |
| 8 | 45.139 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 12.512 | 3.2 | 1.7725 / 49.77 | element 5, asphere |
| 11 | 170.856 | 4.2 | air |  |
| 12 | 33.315 | 1.3 | 1.8335 / 21 | element 6 |
| 13 | 8.489 | 3.2 | 1.7725 / 49.77 | element 7 |
| 14 | -73.627 | d14 | air | asphere |
| 15 | infinity | 5.5 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -2.3031E-04 | -6.0552E-06 | 1.9549E-07 | -4.5141E-09 | -1.0383E-10 |
| 10 | 0 | -4.5072E-05 | -6.0399E-07 | 5.2402E-08 | -1.601E-09 | 1.5809E-11 |
| 14 | 0 | 1.4732E-04 | 1.634E-06 | -1.0337E-07 | 1.38E-08 | -4.6038E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.9 | mm | 0.152 | printed | lens table of Embodiment 42 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Embodiment 42 in text.md |
| f_3 | focal length | position 3 | 6.7 | mm | 0.051 | printed | lens table of Embodiment 42 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
