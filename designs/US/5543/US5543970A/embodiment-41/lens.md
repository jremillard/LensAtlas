# Zoom lens, 7 elements, 37.9 to 6.7 mm, f/2.12 to 1.83

- lens: US5543970A/embodiment-41
- source: US5543970A
- example: Embodiment 41, in text.md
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
| 1 | 37.9 | 2.12 | not given | 20.465 | 1.65 | 5.7 | 3.75 | 3.828795 |
| 2 | 18 | 2.093 | not given | 12.054 | 10.062 | 2.446 | 7.004 | 3.82878 |
| 3 | 6.7 | 1.83 | not given | 1 | 21.115 | 4.604 | 4.846 | 3.829381 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.586 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 14.901 | 1 | air |  |
| 3 | 16.139 | 4.3 | 1.6968 / 56.47 | element 2 |
| 4 | 426.257 | d4 | air |  |
| 5 | -68.241 | 1 | 1.7545 / 51.57 | element 3 |
| 6 | 5.999 | 2.25 | air |  |
| 7 | 29.372 | 1.925 | 1.84666 / 23.82 | element 4 |
| 8 | 1689.846 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 12.696 | 3.2 | 1.7725 / 49.77 | element 5 |
| 11 | 147.788 | 4.2 | air | asphere |
| 12 | 35.397 | 1.3 | 1.8335 / 21 | element 6 |
| 13 | 8.866 | 3.2 | 1.7725 / 49.77 | element 7 |
| 14 | -67.908 | d14 | air | asphere |
| 15 | infinity | 5.5 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -2.7774E-04 | -6.2099E-06 | 1.181E-07 | -5.0638E-09 | -9.6666E-11 |
| 11 | 0 | 5.9774E-05 | -3.0326E-07 | -4.8249E-09 | 1.5627E-10 | 9.9175E-13 |
| 14 | 0 | 1.2746E-04 | 2.0864E-06 | -9.0941E-08 | 1.0499E-08 | -3.1453E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.9 | mm | 0.152 | printed | lens table of Embodiment 41 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Embodiment 41 in text.md |
| f_3 | focal length | position 3 | 6.7 | mm | 0.051 | printed | lens table of Embodiment 41 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
