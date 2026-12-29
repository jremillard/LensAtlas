# Zoom lens, 17 elements, 7.26 to 74.749 mm, f/2.8 to 3.5

- lens: US6825989B2/example-1
- source: US6825989B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.26 to 74.749
- f_number: 2.8 to 3.5
- half_field_deg: 38.45 to 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 17 elements and 3 aspheric
surfaces. The focal length is 7.26 to 74.749 mm at f/2.8 to 3.5, with a half field of 38.45 to 4.12
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d22 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.26 | 2.8 | 38.45 | 1.68869 | 44.76569 | 19.00232 | 1.5 | 8.26323 | 4.69246 |
| 2 | 12.99999 | 3.3795 | not given | 10.56701 | 23.28314 | 11.35026 | 7.83915 | 8.96815 | 5.30046 |
| 3 | 23.29997 | 3.5 | 13.04 | 29.85764 | 12.25974 | 8.661 | 11.97947 | 6.46694 | 6.3506 |
| 4 | 41.72984 | 3.5 | not given | 47.13961 | 6.30842 | 6.27017 | 16.0405 | 5.08222 | 6.06512 |
| 5 | 74.74939 | 3.5 | 4.12 | 57.82811 | 2.57394 | 0.99971 | 22.86634 | 5.08574 | 4.50622 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.6796 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 82.7855 | 0.2 | air |  |
| 3 | 86.4734 | 6.625 | 1.497 / 81.54 | element 2 |
| 4 | -587.8788 | 0.2 | air |  |
| 5 | 67.2317 | 4.9655 | 1.6968 / 55.53 | element 3 |
| 6 | 245.5595 | d6 | air |  |
| 7 | -20800 | 1.7 | 1.7725 / 49.6 | element 4 |
| 8 | 17.9014 | 8.5657 | air |  |
| 9 | -66.4539 | 0.2 | 1.53508 / 40.94 | element 5, asphere |
| 10 | -145.6382 | 1.3 | 1.7725 / 49.6 | element 6 |
| 11 | 275.5575 | 4.1902 | air |  |
| 12 | -23.6269 | 1.179 | 1.48749 / 70.23 | element 7 |
| 13 | -120.2094 | 4.4826 | 1.84666 / 23.78 | element 8 |
| 14 | -36.0216 | d14 | air |  |
| 15 | -13.3441 | 1.3 | 1.7725 / 49.6 | element 9 |
| 16 | -14.7782 | 1.0476 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 22.2411 | 5.1519 | 1.497 / 81.54 | element 10, asphere |
| 19 | -44.3261 | 0.1026 | air |  |
| 20 | 66.0894 | 1.101 | 1.8061 / 40.92 | element 11 |
| 21 | 17.846 | 5.1279 | 1.497 / 81.54 | element 12 |
| 22 | -87.9421 | d22 | air |  |
| 23 | -55.9458 | 0.9 | 1.51633 / 64.14 | element 13 |
| 24 | 13.4125 | 3.2354 | 1.84666 / 23.78 | element 14 |
| 25 | 19.3681 | d25 | air |  |
| 26 | 26.8826 | 4.2125 | 1.497 / 81.54 | element 15, asphere |
| 27 | -27.8744 | 0.15 | air |  |
| 28 | 279.7814 | 4.1538 | 1.618 / 63.33 | element 16 |
| 29 | -15.8089 | 1 | 1.84666 / 23.78 | element 17 |
| 30 | -57.4983 | d30 | air |  |
| 31 | infinity | 16 | 1.51633 / 64.14 |  |
| 32 | infinity | 1 | air |  |
| 33 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 34 | infinity | 1 | air |  |
| 35 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 36 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 2.1263E-05 | 1.5727E-08 | 3.961E-11 |
| 18 | 0 | -1.9875E-05 | -1.3029E-08 | 5.1888E-11 |
| 26 | 0 | -1.7061E-05 | -8.7539E-09 | 1.1345E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.26 | mm | 0.029 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 12.99999 | mm | 0.052 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 23.29997 | mm | 0.0932 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 41.72984 | mm | 0.167 | printed | lens table of Example 1 in text.md |
| f_5 | focal length | position 5 | 74.74939 | mm | 0.299 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
