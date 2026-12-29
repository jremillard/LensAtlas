# Zoom lens, 6 elements, 37.9 to 6.7 mm, f/1.86 to 1.85

- lens: US5543970A/embodiment-44
- source: US5543970A
- example: Embodiment 44, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37.9 to 6.7
- f_number: 1.86 to 1.85
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
and 5 aspheric surfaces. The focal length is 37.9 to 6.7 mm at f/1.86 to 1.85. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 37.9 | 1.864 | not given | 25.558 | 1 | 5 | 4 | 4.780434 |
| 2 | 15 | 2.032 | not given | 12.886 | 13.671 | 2.265 | 6.735 | 4.778567 |
| 3 | 6.7 | 1.85 | not given | 1 | 25.558 | 3.555 | 5.445 | 4.778694 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.665 | 1.1 | 1.84666 / 23.83 | element 1 |
| 2 | 15.821 | 1.05 | air |  |
| 3 | 17.089 | 4 | 1.713 / 53.93 | element 2 |
| 4 | 121.177 | d4 | air | asphere |
| 5 | 69.405 | 0.9 | 1.7725 / 49.77 | element 3 |
| 6 | 5.799 | 3.1 | air |  |
| 7 | 63.792 | 2.4 | 1.84666 / 23.83 | element 4, asphere |
| 8 | -52.758 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 8.012 | 1.1 | 1.84666 / 23.82 | element 5, asphere |
| 11 | 5.253 | 5.5 | 1.67 / 57.07 | element 6 |
| 12 | -5964.804 | d12 | air | asphere |
| 13 | infinity | 5.5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -1.8599E-06 | 8.2018E-08 | -1.3008E-09 | 8.4606E-12 | -2.2363E-14 |
| 7 | 0 | -2.1529E-04 | 7.1478E-06 | 5.9554E-07 | -5.6172E-08 | 1.4442E-09 |
| 8 | 0 | -4.4631E-04 | 1.0449E-05 | -4.8774E-07 | 3.7887E-09 | 1.2638E-10 |
| 10 | 0 | 4.8856E-05 | 1.6289E-06 | 1.6836E-08 | -1.3196E-09 | 5.0564E-11 |
| 12 | 0 | 5.483E-04 | 1.8035E-06 | 7.2199E-07 | -4.0373E-08 | 1.6691E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.9 | mm | 0.152 | printed | lens table of Embodiment 44 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | lens table of Embodiment 44 in text.md |
| f_3 | focal length | position 3 | 6.7 | mm | 0.051 | printed | lens table of Embodiment 44 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
