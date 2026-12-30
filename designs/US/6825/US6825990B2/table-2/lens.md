# Zoom lens, 25 elements, 1 to 18 mm

- lens: US6825990B2/table-2
- source: US6825990B2
- example: Table 2 in text.md
- type: zoom lens
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 1 to 18
- half_field_deg: 36.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
25 elements and 1 aspheric surface. The focal length is 1 to 18 mm, with a half field of 36.25
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 24.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d11 | d20 | d23 | d44 |
|---|---|---|---|---|---|---|
| 1 | 1 | 36.25 | 0.08 | 7.16 | 0.29 | 1.020227 |
| 2 | 2.06 | not given | 2.94 | 3.89 | 0.71 | 1.010431 |
| 3 | 4.06 | not given | 4.72 | 1.82 | 1.01 | 1.005713 |
| 4 | 14.7 | not given | 6.59 | 0.47 | 0.48 | 1.011264 |
| 5 | 18 | not given | 6.75 | 0.61 | 0.18 | 1.000843 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.9573 | 0.24 | 1.79025 | element 1 |
| 2 | 30.0203 | 0.8515 | air |  |
| 3 | 78.0457 | 0.24 | 1.81264 | element 2 |
| 4 | 13.977 | 2.0645 | 1.43985 | element 3 |
| 5 | -20.9743 | 0.02 | air |  |
| 6 | 24.9264 | 1.1292 | 1.6052 | element 4 |
| 7 | -39.714 | 0.7266 | air |  |
| 8 | 14.2826 | 1.4278 | 1.49845 | element 5 |
| 9 | -36.6365 | 0.02 | air |  |
| 10 | 8.3007 | 0.8977 | 1.73234 | element 6 |
| 11 | 18.73 | d11 | air |  |
| 12 | 17.2263 | 0.0933 | 1.88815 | element 7, asphere |
| 13 | 2.023 | 0.7765 | air |  |
| 14 | -16.8024 | 0.8726 | 1.81643 | element 8 |
| 15 | -1.8979 | 0.0933 | 1.82017 | element 9 |
| 16 | 5.0474 | 0.1466 | air |  |
| 17 | 3.2941 | 0.7571 | 1.57047 | element 10 |
| 18 | -4.0079 | 0.0787 | air |  |
| 19 | -3.1712 | 0.0933 | 1.88815 | element 11 |
| 20 | -18.0496 | d20 | air |  |
| 21 | -3.5834 | 0.0933 | 1.74678 | element 12 |
| 22 | 6.3668 | 0.3733 | 1.85504 | element 13 |
| 23 | -97.86 | d23 | air |  |
| 24 | infinity | 0.1733 | air | stop |
| 25 | 168.4641 | 0.6109 | 1.66152 | element 14 |
| 26 | -4.4111 | 0.02 | air |  |
| 27 | 11.1625 | 0.3447 | 1.51977 | element 15 |
| 28 | -1200 | 0.02 | air |  |
| 29 | 10.5857 | 0.7931 | 1.52458 | element 16 |
| 30 | -3.9079 | 0.24 | 1.83945 | element 17 |
| 31 | -21.0878 | 3.3333 | air |  |
| 32 | 10.2483 | 0.7729 | 1.51825 | element 18 |
| 33 | -5.8053 | 0.1364 | air |  |
| 34 | -9.2298 | 0.24 | 1.83945 | element 19 |
| 35 | 4.2865 | 1.1027 | 1.51825 | element 20 |
| 36 | -7.7621 | 0.3999 | air |  |
| 37 | 10.0271 | 0.8147 | 1.48915 | element 21 |
| 38 | -3.893 | 0.24 | 1.83932 | element 22 |
| 39 | -25.1689 | 0.0366 | air |  |
| 40 | 7.0822 | 0.6865 | 1.51825 | element 23 |
| 41 | -8.9491 | 0.6 | air |  |
| 42 | infinity | 4 | 1.60718 | element 24 |
| 43 | infinity | 2.16 | 1.51825 | element 25 |
| 44 | infinity | d44 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 8.589 | -3.332E-04 | 3.651E-03 | -1.912E-04 | -6.001E-04 | -9.353E-05 | 1.193E-04 | 2.253E-04 | -6.848E-05 | -7.33E-05 | 2.671E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 2.06 | mm | 0.00824 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 4.06 | mm | 0.0162 | printed | Table 2 in text.md |
| f_4 | focal length | position 4 | 14.7 | mm | 0.0588 | printed | Table 2 in text.md |
| f_5 | focal length | position 5 | 18 | mm | 0.072 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths with the shortest focal length as unit; they are entered as mm.
- The patent also has odd aspheric terms: A' to E' are taken as those of h³, h⁵, h⁷, h⁹ and h¹¹, B
  to F as those of h⁴ to h¹². Its formula is only a picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
