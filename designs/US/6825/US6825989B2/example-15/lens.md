# Zoom lens, 16 elements, 7.286 to 74.698 mm, f/2.8 to 3.5

- lens: US6825989B2/example-15
- source: US6825989B2
- example: Example 15, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.286 to 74.698
- f_number: 2.8 to 3.5
- half_field_deg: 38.41 to 4.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 16 elements and 3 aspheric
surfaces. The focal length is 7.286 to 74.698 mm at f/2.8 to 3.5, with a half field of 38.41 to 4.13
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d16 | d21 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.28638 | 2.8 | 38.41 | 1 | 56.60227 | 20.20946 | 2.22975 | 8.05739 | 6.1942 |
| 2 | 13.09183 | 3.0933 | not given | 12.01687 | 27.25102 | 14.09927 | 4.07145 | 8.70338 | 9.2233 |
| 3 | 23.29942 | 3.5 | 13.04 | 29.52891 | 13.50469 | 10.84298 | 6.73846 | 6.5436 | 12.5533 |
| 4 | 41.5511 | 3.5 | not given | 47.09799 | 7.09969 | 7.36903 | 9.29928 | 6.01591 | 8.60639 |
| 5 | 74.69787 | 3.5 | 4.13 | 58.40761 | 2.5 | 1.55935 | 14.66227 | 6.08811 | 14.3862 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.6548 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 79.4364 | 0.4361 | air |  |
| 3 | 85.8501 | 6.6634 | 1.60311 / 60.64 | element 2 |
| 4 | 40600 | 0.2 | air |  |
| 5 | 59.6705 | 6.1756 | 1.497 / 81.54 | element 3 |
| 6 | 294.2591 | d6 | air |  |
| 7 | 98.7402 | 1.5 | 1.7725 / 49.6 | element 4 |
| 8 | 14.893 | 9.4296 | air |  |
| 9 | -32.3971 | 1.3643 | 1.7725 / 49.6 | element 5 |
| 10 | 70.862 | 2.0091 | air |  |
| 11 | -72.321 | 0.2 | 1.53508 / 40.94 | element 6, asphere |
| 12 | -200 | 1.2 | 1.6935 / 53.2 | element 7 |
| 13 | 67.0853 | 0.2 | air |  |
| 14 | 44.8428 | 6.9613 | 1.68893 / 31.07 | element 8 |
| 15 | -35.6841 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 21.0081 | 2.9255 | 1.497 / 81.54 | element 9, asphere |
| 18 | -984000 | 0.1774 | air |  |
| 19 | 34.1654 | 1.1208 | 1.7725 / 49.6 | element 10 |
| 20 | 14.0687 | 4.9352 | 1.497 / 81.54 | element 11 |
| 21 | -74.9646 | d21 | air |  |
| 22 | -61.8007 | 0.9 | 1.51633 / 64.14 | element 12 |
| 23 | 16.0108 | 1.8375 | 1.84666 / 23.78 | element 13 |
| 24 | 22.557 | d24 | air |  |
| 25 | 32.5943 | 4.3313 | 1.497 / 81.54 | element 14, asphere |
| 26 | -33.8655 | 0.15 | air |  |
| 27 | 53.1963 | 1.1524 | 1.84666 / 23.78 | element 15 |
| 28 | 18.3125 | 3.6734 | 1.497 / 81.54 | element 16 |
| 29 | -121.7913 | d29 | air |  |
| 30 | infinity | 16 | 1.51633 / 64.14 |  |
| 31 | infinity | 1 | air |  |
| 32 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 33 | infinity | 1 | air |  |
| 34 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 35 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 5.6253E-06 | 8.1204E-09 | -1.5465E-10 |
| 17 | 0 | -1.0911E-05 | -8.6347E-10 | -3.2657E-11 |
| 25 | 0 | -1.8333E-05 | -3.1998E-09 | 1.0415E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.28638 | mm | 0.0291 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 13.09183 | mm | 0.0524 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 23.29942 | mm | 0.0932 | printed | lens table of Example 15 in text.md |
| f_4 | focal length | position 4 | 41.5511 | mm | 0.166 | printed | lens table of Example 15 in text.md |
| f_5 | focal length | position 5 | 74.69787 | mm | 0.299 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed spaces of positions 2 and 4 give the printed focal length, but the image does not lie
  in the same plane as at positions 1, 3 and 5. The last of these spaces is probably misprinted
  there.
