# Wide-angle lens, 14 elements, 20.4 mm, f/1.85009

- lens: US12298593B2/example-7
- source: US12298593B2
- example: Example 7, in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 20.4
- f_number: 1.85009
- half_field_deg: 48.0677
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Nikon from a patent on optical systems with two focusing groups. It has 14
elements and 5 aspheric surfaces. The focal length is 20.4 mm at f/1.85009, with a half field of
48.0677 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d12 | d15 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.4 | infinity | 1.85009 | 48.0677 | 6.0921 | 4.3398 | 9.0834 | 2.9645 |
| 2 | not given | 84.0279 | not given | not given | 2.2355 | 8.1964 | 5.6834 | 6.3646 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.4192 | 2.2 | 1.768494 / 44.86 | element 1 |
| 2 | 25.3748 | 9.4393 | air |  |
| 3 | 73.0366 | 1.65 | 1.611353 / 59.1 | element 2 |
| 4 | 28.1065 | 0.15 | 1.5138 / 52.97 | element 3 |
| 5 | 23.3508 | 8.7999 | air | asphere |
| 6 | 314.3211 | 3.3152 | 1.92286 / 20.88 | element 4 |
| 7 | -230.9882 | 3.9581 | air |  |
| 8 | -54.6239 | 2.1432 | 1.62004 / 36.4 | element 5 |
| 9 | 34.0933 | 10.717 | 1.83481 / 42.73 | element 6 |
| 10 | -93.8515 | 0.2008 | air |  |
| 11 | 45.4462 | 5.5158 | 1.83481 / 42.73 | element 7 |
| 12 | -76941.345 | d12 | air |  |
| 13 | 40.4893 | 4.1495 | 1.49782 / 82.57 | element 8 |
| 14 | -135.4706 | 1.2 | 1.80809 / 22.74 | element 9 |
| 15 | 126.4048 | d15 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | -20.6195 | 1.7865 | 1.860999 / 37.1 | element 10, asphere |
| 18 | -32.1327 | 1.4206 | air | asphere |
| 19 | 102.6671 | 7.8877 | 1.49782 / 82.57 | element 11 |
| 20 | -16.3909 | d20 | air |  |
| 21 | 57.0592 | 2.6167 | 1.710936 / 47.27 | element 12 |
| 22 | 304.2075 | 4.109 | air |  |
| 23 | -22.4255 | 1.3 | 1.68948 / 31.02 | element 13, asphere |
| 24 | 61.5136 | 2.0782 | air |  |
| 25 | 36.1918 | 2.6262 | 1.82098 / 42.5 | element 14, asphere |
| 26 | infinity | 12.6819 | air |  |
| 27 | infinity | 1.6 | 1.5168 / 63.88 | filter |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -1 | 4.47584E-07 | -6.2219E-09 | 1.22365E-11 | -3.40101E-14 | 3.2669E-17 |
| 17 | -1 | 9.62834E-05 | -4.19153E-07 | -3.28271E-09 | 2.90182E-11 | -1.3502E-13 |
| 18 | 0 | 1.33216E-04 | -1.90915E-07 | -3.3692E-09 | 2.71394E-11 | -8.3703E-14 |
| 23 | 0.9124 | 1.43602E-04 | -8.35674E-07 | 5.32507E-09 | -1.97434E-11 | 3.4513E-14 |
| 25 | 0 | -8.47161E-05 | 4.39056E-07 | -2.13972E-09 | 6.18894E-12 | -7.1916E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.4 | mm | 0.0816 | printed | lens table of Example 7 in text.md |
| m | magnification | position 2 | -0.1972 |  | 0.002 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
