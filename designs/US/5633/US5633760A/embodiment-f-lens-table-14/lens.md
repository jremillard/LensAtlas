# Zoom lens, 7 elements, 28.382 to 54.881 mm, f/4 to 7.8

- lens: US5633760A/embodiment-f-lens-table-14
- source: US5633760A
- example: Embodiment f lens table 14, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.382 to 54.881
- f_number: 4 to 7.8
- half_field_deg: 38.5 to 21.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 28.382 to 54.881 mm at f/4 to 7.8, with a half field of 38.5 to 21.95
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.3818 | 4 | 38.5 | 10.6697 | 6.711882 |
| 2 | 40.1871 | not given | not given | 6.0156 | 19.078714 |
| 3 | 54.881 | 7.8 | 21.95 | 3.0198 | 34.471605 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -253.4924 | 1.3814 | 1.7424 / 49.4 | element 1, asphere |
| 2 | 23.6918 | 0.8791 | air | asphere |
| 3 | 50.2199 | 2.5116 | 1.66755 / 42 | element 2 |
| 4 | -18.4561 | 0.3139 | air |  |
| 5 | -14.2511 | 1.2558 | 1.80384 / 33.9 | element 3 |
| 6 | 15.5302 | 3.1395 | 1.57501 / 41.6 | element 4 |
| 7 | -16.1968 | 1.8837 | air |  |
| 8 | 82.7337 | 3.3907 | 1.5186 / 70.1 | element 5 |
| 9 | -11.6146 | 1.507 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -64.122 | 3.3907 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -56.3781 | 6.6557 | air |  |
| 13 | -9.769 | 1.2558 | 1.67003 / 47.1 | element 7 |
| 14 | -33.3507 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -899.7 | 1.354E-05 | 2.047E-07 | -7.638E-09 | 7.882E-11 |
| 2 | 11.13 | 8.422E-05 | 5.091E-07 | -1.451E-08 | 1.213E-10 |
| 11 | -1.6527 | 4.368E-05 | 2.725E-07 | 7.977E-11 | 2.741E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3818 | mm | 0.114 | printed | lens table of Embodiment f lens table 14 in text.md |
| f_2 | focal length | position 2 | 40.1871 | mm | 0.161 | printed | lens table of Embodiment f lens table 14 in text.md |
| f_3 | focal length | position 3 | 54.881 | mm | 0.22 | printed | lens table of Embodiment f lens table 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
