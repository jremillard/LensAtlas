# Zoom lens, 16 elements, 7.337 to 74.694 mm, f/2.8 to 3.5

- lens: US6825989B2/example-14
- source: US6825989B2
- example: Example 14, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.337 to 74.694
- f_number: 2.8 to 3.5
- half_field_deg: 38.27 to 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 16 elements and 3 aspheric
surfaces. The focal length is 7.337 to 74.694 mm at f/2.8 to 3.5, with a half field of 38.27 to 4.12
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
| 1 | 7.33668 | 2.8 | 38.27 | 1 | 55.59662 | 20.18772 | 2.76426 | 7.71856 | 4.7056 |
| 2 | 13.24737 | 3.0902 | not given | 11.42124 | 25.85692 | 14.53075 | 4.80624 | 7.83389 | 8.311 |
| 3 | 23.30078 | 3.5 | 13 | 30.94061 | 13.75365 | 11.35844 | 7.15711 | 6.0472 | 10.7932 |
| 4 | 42.13815 | 3.5 | not given | 48.29039 | 6.56339 | 7.51283 | 10.16404 | 4.97905 | 8.56974 |
| 5 | 74.69414 | 3.5 | 4.12 | 59.3021 | 2.5 | 1.55935 | 16.30729 | 4.2744 | 13.1442 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.1093 | 2.6 | 1.84666 / 23.78 | element 1 |
| 2 | 78.9815 | 0.29 | air |  |
| 3 | 83.6308 | 7.136 | 1.497 / 81.54 | element 2 |
| 4 | 81360 | 0.2 | air |  |
| 5 | 64.0026 | 7.2854 | 1.497 / 81.54 | element 3 |
| 6 | 406.9074 | d6 | air |  |
| 7 | 173.0596 | 1.5 | 1.7725 / 49.6 | element 4 |
| 8 | 14.7807 | 8.6963 | air |  |
| 9 | -33.4479 | 1.3643 | 1.7725 / 49.6 | element 5 |
| 10 | 82.7642 | 1.5769 | air |  |
| 11 | -78.1187 | 0.4088 | 1.6668 / 33.05 | element 6, asphere |
| 12 | 518.9177 | 1.2 | 1.6935 / 53.2 | element 7 |
| 13 | 55.8817 | 0.0065 | air |  |
| 14 | 43.142 | 5.9081 | 1.68893 / 31.07 | element 8 |
| 15 | -31.805 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 21.9025 | 3.3063 | 1.497 / 81.54 | element 9, asphere |
| 18 | -1082000 | 0.2991 | air |  |
| 19 | 30.2359 | 1.1208 | 1.7725 / 49.6 | element 10 |
| 20 | 14.9061 | 5.0481 | 1.497 / 81.54 | element 11 |
| 21 | -81.9434 | d21 | air |  |
| 22 | -101.203 | 0.9 | 1.51633 / 64.14 | element 12 |
| 23 | 15.4168 | 1.8234 | 1.84666 / 23.78 | element 13 |
| 24 | 20.2251 | d24 | air |  |
| 25 | 42.965 | 4.1635 | 1.497 / 81.54 | element 14, asphere |
| 26 | -21.2353 | 0.15 | air |  |
| 27 | -231.8094 | 2.6973 | 1.497 / 81.54 | element 15 |
| 28 | -16.2244 | 1.2276 | 1.84666 / 23.78 | element 16 |
| 29 | -47.08 | d29 | air |  |
| 30 | infinity | 16 | 1.51633 / 64.14 |  |
| 31 | infinity | 1 | air |  |
| 32 | infinity | 2.6 | 1.54771 / 62.84 |  |
| 33 | infinity | 1 | air |  |
| 34 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 35 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 8.8203E-06 | 9.5199E-09 | -4.6923E-11 |
| 17 | 0 | -1.2806E-05 | -2.1296E-09 | -2.5132E-11 |
| 25 | 0 | -1.7844E-05 | 8.4598E-10 | 1.307E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.33668 | mm | 0.0293 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 13.24737 | mm | 0.053 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 23.30078 | mm | 0.0932 | printed | lens table of Example 14 in text.md |
| f_4 | focal length | position 4 | 42.13815 | mm | 0.169 | printed | lens table of Example 14 in text.md |
| f_5 | focal length | position 5 | 74.69414 | mm | 0.299 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed spaces of positions 2 and 4 give the printed focal length, but the image does not lie
  in the same plane as at positions 1, 3 and 5. The last of these spaces is probably misprinted
  there.
