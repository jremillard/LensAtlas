# Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.7

- lens: US5283693A/embodiment-23
- source: US5283693A
- example: Embodiment 23, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 5
elements and 6 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.7. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | not given | 18.728 | 8.55 | 36.659323 |
| 2 | 49.5 | 5.2 | not given | 8.755 | 18.118 | 36.658219 |
| 3 | 68 | 5.7 | not given | 1.5 | 31.263 | 36.659163 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -342.711 | 1.515 | 1.765 / 46.25 | element 1, asphere |
| 2 | 19.145 | 4.738 | air |  |
| 3 | 42.2 | 4.222 | 1.7552 / 27.51 | element 2, asphere |
| 4 | 199.223 | d4 | air | asphere |
| 5 | infinity | 3 | air | stop |
| 6 | 14.487 | 6.2 | 1.5817 / 69.75 | element 3, asphere |
| 7 | -193.57 | 4.464 | air |  |
| 8 | -59.348 | 3.061 | 1.84666 / 23.82 | element 4, asphere |
| 9 | 733.536 | d9 | air | asphere |
| 10 | 40.277 | 2 | 1.7552 / 27.51 | element 5 |
| 11 | 33.55 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.3483E-05 | -1.9746E-07 | 1.9058E-09 | -8.6483E-12 | 2.3793E-14 |
| 3 | 0 | -9.4605E-05 | 3.9144E-08 | -3.4518E-09 | -1.3838E-11 | -6.7019E-15 |
| 4 | 0 | -8.2213E-05 | 1.966E-07 | -7.6263E-09 | 5.7621E-11 | -2.2104E-13 |
| 6 | 0 | -8.8609E-06 | -5.825E-08 | 6.2214E-10 | -7.0746E-12 | 4.2625E-14 |
| 8 | 0 | 7.0467E-05 | 1.6893E-07 | -6.1804E-09 | 1.7539E-12 | -7.6304E-14 |
| 9 | 0 | 1.4195E-04 | 3.4389E-07 | 2.1065E-09 | -1.772E-11 | -4.1558E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 23 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 23 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 23 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
