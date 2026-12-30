# Zoom lens, 15 elements, 14.69 to 53.09 mm, f/2.85 to 3.57

- lens: US7009780B2/lens-table-3
- source: US7009780B2
- example: Lens table 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.69 to 53.09
- f_number: 2.85 to 3.57
- half_field_deg: 37.17 to 11.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and apparatus using the same". It has
15 elements and 3 aspheric surfaces. The focal length is 14.69 to 53.09 mm at f/2.85 to 3.57, with a
half field of 37.17 to 11.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d19 | d27 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.69 | 2.85 | 37.17 | 1 | 7.94 | 6.09 | 10.45 | 29.21 | 1.300092 |
| 2 | 28.1 | not given | not given | 16.33 | 3.7 | 1.37 | 6.44 | 39.43 | 1.35952 |
| 3 | 53.09 | 3.57 | 11.85 | 31.63 | 1.46 | 1 | 1 | 51.02 | 1.277555 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.4777 | 2.5 | 1.78472 / 25.68 | element 1 |
| 2 | 43.7011 | 5.84 | 1.60311 / 60.64 | element 2 |
| 3 | 120.2886 | 0.15 | air |  |
| 4 | 50.8706 | 4.15 | 1.7725 / 49.6 | element 3 |
| 5 | 116.5737 | d5 | air |  |
| 6 | 48.0592 | 1.79 | 1.7725 / 49.6 | element 4 |
| 7 | 11.9943 | 5.96 | air |  |
| 8 | 402.0321 | 1.3 | 1.72916 / 54.68 | element 5 |
| 9 | 22.3938 | 2.08 | air |  |
| 10 | 499.9999 | 1.5 | 1.58213 / 59.38 | element 6 |
| 11 | 31.4025 | 1.87 | air | asphere |
| 12 | 32.5882 | 3.64 | 1.84666 / 23.78 | element 7 |
| 13 | -56.5538 | d13 | air |  |
| 14 | 97.862 | 1 | 1.68893 / 31.07 | element 8 |
| 15 | 14.9639 | 4.48 | 1.51742 / 52.43 | element 9 |
| 16 | -77.7981 | 0.71 | air |  |
| 17 | -27.5251 | 1.4 | 1.58213 / 59.38 | element 10, asphere |
| 18 | -499.9997 | d18 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | 18.3735 | 5.94 | 1.51533 / 64.14 | element 11 |
| 21 | -516.7792 | 0.28 | air | asphere |
| 22 | 38.9054 | 1.45 | 1.741 / 52.64 | element 12 |
| 23 | 15.3846 | 9.44 | 1.48749 / 70.23 | element 13 |
| 24 | -23.3077 | 0.2 | air |  |
| 25 | -278.1573 | 1.15 | 1.8061 / 40.92 | element 14 |
| 26 | 17.639 | 7 | 1.48749 / 70.23 | element 15 |
| 27 | -34.6815 | d27 | air |  |
| 28 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.4 | air |  |
| 30 | infinity | 0.5 | 1.542 / 77.4 |  |
| 31 | infinity | 2.8 | 1.54771 / 62.84 |  |
| 32 | infinity | 0.5 | air |  |
| 33 | infinity | 0.762 | 1.5231 / 54.49 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -1.5917E-05 | -4.1799E-08 | -6.0084E-10 | 9.0292E-12 | -5.9555E-14 |
| 17 | 0 | 2.2092E-05 | 6.9507E-08 | -5.0225E-10 | 2.0146E-12 | 2.2283E-15 |
| 21 | 0 | 5.7666E-05 | 1.9404E-08 | 4.2423E-10 | -5.5638E-12 | 1.9633E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.69 | mm | 0.0588 | printed | lens table of Lens table 3 in text.md |
| f_2 | focal length | position 2 | 28.1 | mm | 0.112 | printed | lens table of Lens table 3 in text.md |
| f_3 | focal length | position 3 | 53.09 | mm | 0.212 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
