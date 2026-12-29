# Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6

- lens: US5446592A/embodiment-28
- source: US5446592A
- example: Embodiment 28, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68
- f_number: 4.6 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 5
elements and 7 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.6. The table gives 3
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
| 1 | 36 | 4.6 | not given | 17.575 | 8.55 | 35.268203 |
| 2 | 49.5 | 5.2 | not given | 8.269 | 17.969 | 35.258293 |
| 3 | 68 | 5.6 | not given | 1.5 | 30.911 | 35.239913 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.57 | 1.506 | 1.765 / 46.25 | element 1, asphere |
| 2 | 18.987 | 4.402 | air |  |
| 3 | 40.293 | 4.077 | 1.7552 / 27.51 | element 2, asphere |
| 4 | 80.378 | d4 | air | asphere |
| 5 | infinity | 3 | air | stop |
| 6 | 14.279 | 5.979 | 1.5817 / 69.75 | element 3, asphere |
| 7 | -218.016 | 4.311 | air |  |
| 8 | -68.183 | 2.443 | 1.84666 / 23.82 | element 4, asphere |
| 9 | 772.189 | d9 | air | asphere |
| 10 | 26.286 | 2 | 1.7552 / 27.51 | element 5 |
| 11 | 22.664 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.8346E-05 | -1.0323E-07 | 1.0047E-09 | -2.3578E-12 | 6.2032E-15 |
| 3 | 0 | -8.5642E-05 | 4.8474E-08 | -3.3489E-09 | -1.3053E-11 | 1.9753E-14 |
| 4 | 0 | -8.4277E-05 | 2.1387E-07 | -7.4796E-09 | 5.7863E-11 | -2.2798E-13 |
| 6 | 0 | -6.3596E-06 | -4.512E-08 | 5.8667E-10 | -3.6849E-12 | 1.7484E-14 |
| 8 | 0 | 6.8365E-05 | 7.3118E-08 | -5.2986E-09 | -1.1807E-12 | -1.7058E-13 |
| 9 | 0 | 1.421E-04 | 3.3461E-07 | 2.0657E-09 | -1.6907E-11 | -4.0581E-13 |
| 11 | 0 | 2.4421E-06 | -5.3652E-08 | 1.8992E-10 | 1.7396E-12 | -1.3502E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 28 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 28 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 28 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
