# Zoom lens, 5 elements, 36 to 68 mm, f/4.6 to 5.6

- lens: US5283693A/embodiment-24
- source: US5283693A
- example: Embodiment 24, in text.md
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
elements and 6 aspheric surfaces. The focal length is 36 to 68 mm at f/4.6 to 5.6. The table gives 3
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
| 1 | 36 | 4.6 | not given | 21.229 | 8.55 | 36.053546 |
| 2 | 49.5 | 5.2 | not given | 9.807 | 17.671 | 36.054745 |
| 3 | 68 | 5.6 | not given | 1.5 | 30.202 | 36.055563 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -102.514 | 1.511 | 1.765 / 46.25 | element 1, asphere |
| 2 | 21.698 | 4.883 | air |  |
| 3 | 42.641 | 3.982 | 1.7552 / 27.51 | element 2, asphere |
| 4 | 516.54 | d4 | air | asphere |
| 5 | infinity | 3 | air | stop |
| 6 | 13.837 | 6.207 | 1.5817 / 69.75 | element 3, asphere |
| 7 | -1302.236 | 4.546 | air |  |
| 8 | -53.085 | 2.625 | 1.84666 / 23.82 | element 4, asphere |
| 9 | 575.947 | d9 | air | asphere |
| 10 | 33.128 | 2 | 1.7552 / 27.51 | element 5 |
| 11 | 28.028 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.267E-05 | -2.4306E-07 | 1.9305E-09 | -6.1565E-12 | 9.8368E-15 |
| 3 | 0 | -1.0171E-04 | 6.1873E-08 | -3.8649E-09 | -1.3026E-11 | -1.7598E-14 |
| 4 | 0 | -8.0693E-05 | 1.8595E-07 | -7.7617E-09 | 5.6569E-11 | -2.2123E-13 |
| 6 | 0 | -5.3267E-06 | -1.1274E-08 | 3.926E-10 | -7.047E-12 | 6.3046E-14 |
| 8 | 0 | 6.0099E-05 | 1.1833E-07 | -7.2284E-09 | -5.716E-12 | -1.1591E-13 |
| 9 | 0 | 1.4385E-04 | 3.5073E-07 | 2.1307E-09 | -1.819E-11 | -4.2112E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 24 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 24 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 24 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
