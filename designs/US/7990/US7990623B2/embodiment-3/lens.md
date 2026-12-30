# Zoom lens, 11 elements, 6 to 16.8 mm, f/3.6 to 4.03

- lens: US7990623B2/embodiment-3
- source: US7990623B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 16.8
- f_number: 3.6 to 4.03
- half_field_deg: 31.76 to 11.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging capturing device". It has 11
elements and 5 aspheric surfaces. The focal length is 6 to 16.8 mm at f/3.6 to 4.03, with a half
field of 31.76 to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 3.6 | 31.76 | 0.5 | 6.927 | 5.195 | 0.763 |
| 2 | 10.04 | not given | not given | 4.41 | 3.082 | 2.944 | 2.95 |
| 3 | 16.8 | 4.03 | 11.75 | 8.085 | 0.5 | 0.2 | 4.601 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.2816 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 7.2151 | 1.581 | air |  |
| 3 | infinity | 7.2 | 1.835 / 43 |  |
| 4 | infinity | 0.283 | air |  |
| 5 | 16.7513 | 2.183 | 1.7725 / 49.6 | element 2, asphere |
| 6 | -15.4553 | d6 | air | asphere |
| 7 | 206.7025 | 0.701 | 1.883 / 40.8 | element 3 |
| 8 | 9.1328 | 0.842 | air |  |
| 9 | -14.4557 | 0.5 | 1.8042 / 46.5 | element 4 |
| 10 | 8.7736 | 1.212 | 1.92286 / 20.9 | element 5 |
| 11 | 29.7228 | d11 | air |  |
| 12 | 11.3658 | 1.495 | 1.816 / 46.6 | element 6, asphere |
| 13 | -27.3628 | 0.809 | air | asphere |
| 14 | infinity | 1 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 10.7122 | 1.677 | 1.6968 / 55.5 | element 7, asphere |
| 17 | -6.5804 | 0.5 | 1.883 / 40.8 | element 8 |
| 18 | -20.8793 | d18 | air |  |
| 19 | -120.1746 | 0.5 | 1.92286 / 20.9 | element 9 |
| 20 | 5.7933 | 1.56 | air |  |
| 21 | 9.558 | 1.459 | 1.48749 / 70.4 | element 10 |
| 22 | -37.575 | 1.247 | air |  |
| 23 | 18.1603 | 1.621 | 1.48749 / 70.4 | element 11 |
| 24 | -21.4035 | 5.863 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -9.74315E-05 | 4.26731E-08 | 2.06705E-08 | -6.15153E-09 |
| 6 | 0 | -8.43346E-05 | 1.88987E-06 | -1.03418E-07 | -2.79223E-09 |
| 12 | 0 | -4.58625E-04 | -1.50826E-05 | -7.82015E-07 | -6.59676E-08 |
| 13 | 0 | -3.00769E-04 | -6.91038E-06 | -2.17307E-06 | 2.40485E-08 |
| 16 | 0 | -1.50825E-04 | 9.01371E-06 | -8.12611E-07 | 3.82105E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 10.04 | mm | 0.0402 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 16.8 | mm | 0.0672 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
