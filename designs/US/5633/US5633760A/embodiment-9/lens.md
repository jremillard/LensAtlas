# Zoom lens, 7 elements, 28.388 to 54.875 mm, f/4 to 7.9

- lens: US5633760A/embodiment-9
- source: US5633760A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.388 to 54.875
- f_number: 4 to 7.9
- half_field_deg: 36.8 to 21.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.388 to 54.875 mm at f/4 to 7.9, with a half field of 36.8 to 21.95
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
| 1 | 28.3882 | 4 | 36.8 | 12.2468 | 7.162197 |
| 2 | 40.1893 | not given | not given | 6.3948 | 20.986227 |
| 3 | 54.8751 | 7.9 | 21.95 | 2.6274 | 38.189442 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.4733 | 1.507 | 1.77279 / 49.4 | element 1 |
| 2 | 39.5118 | 3.1395 | air |  |
| 3 | 17.6256 | 3.3907 | 1.64831 / 33.8 | element 2, asphere |
| 4 | -45.7168 | 1.0046 | air |  |
| 5 | -13.8657 | 1.507 | 1.80384 / 33.9 | element 3 |
| 6 | 23.9837 | 3.3907 | 1.51823 / 59 | element 4 |
| 7 | -12.3057 | 0.2512 | air |  |
| 8 | 28.7016 | 2.7628 | 1.5186 / 69.9 | element 5 |
| 9 | -24.1907 | 1.7171 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -23.2902 | 3.0139 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -16.5211 | 5.2744 | air |  |
| 13 | -11.6765 | 1.507 | 1.7481 / 52.3 | element 7 |
| 14 | -95.1569 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.989E-05 | -1.043E-09 | -1.19E-08 | 1.632E-10 |
| 11 | 0 | 6.652E-06 | -9.996E-08 | -8.917E-10 | 2.542E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3882 | mm | 0.114 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 40.1893 | mm | 0.161 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 54.8751 | mm | 0.22 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
