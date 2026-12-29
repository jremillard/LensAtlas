# Zoom lens, 10 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-20
- source: US5257135A
- example: Embodiment 20, in text.md
- type: zoom lens
- elements: 10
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

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 10
elements and 10 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.1 to 5.8. The table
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | not given | 1 | 11.304 | 7 | 5 | 37.725319 |
| 2 | 50 | 5.2 | not given | 5.547 | 5.441 | 3 | 2.5 | 52.087742 |
| 3 | 82.5 | 5.8 | not given | 15.315 | 1.5 | 1 | 0.5 | 58.027415 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.587 | 1.2 | 1.84666 / 23.82 | element 1, asphere |
| 2 | 42.778 | 6.5 | 1.67 / 57.07 | element 2 |
| 3 | 406.876 | 0.1 | air |  |
| 4 | 25.817 | 4 | 1.6968 / 56.47 | element 3 |
| 5 | 35.048 | d5 | air | asphere |
| 6 | 47.975 | 1.7 | 1.85 / 40.04 | element 4, asphere |
| 7 | 11.976 | 6 | air |  |
| 8 | 452 | 2.5 | 1.72 / 54.71 | element 5, asphere |
| 9 | 20.735 | 1.5 | air | asphere |
| 10 | 30.815 | 2.5 | 1.80518 / 25.43 | element 6, asphere |
| 11 | 400.072 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 18.014 | 6 | 1.51823 / 58.96 | element 7, asphere |
| 14 | -37.98 | 0.2 | air |  |
| 15 | -34.527 | 2 | 1.6815 / 36.64 | element 8 |
| 16 | -77.673 | d16 | air | asphere |
| 17 | 31.242 | 3 | 1.51823 / 58.96 | element 9, asphere |
| 18 | -32.686 | 1.5 | air |  |
| 19 | 49.513 | 2 | 1.84666 / 23.82 | element 10 |
| 20 | 17.759 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.256E-05 | 3.9793E-08 | 1.0728E-09 |
| 5 | 0 | 8.1757E-09 | 5.9226E-11 | 9.3066E-14 |
| 6 | 0 | -1.256E-05 | 3.9793E-08 | 1.0728E-09 |
| 8 | 0 | -2.7986E-05 | 3.9793E-08 | 1.0728E-09 |
| 9 | 0 | -4.3677E-05 | 1.9763E-08 | 2.0699E-09 |
| 10 | 0 | -2.1178E-05 | 7.3876E-08 | -6.2237E-10 |
| 11 | 0 | -4.5681E-05 | 5.612E-08 | -1.5097E-09 |
| 13 | 0 | 3.6245E-06 | 6.482E-08 | 2.3685E-09 |
| 16 | 0 | 2.8775E-05 | 1.9246E-07 | 2.4351E-09 |
| 17 | 0 | -3.5488E-05 | 6.4172E-08 | -1.3699E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 20 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 20 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
