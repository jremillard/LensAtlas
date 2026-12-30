# Zoom lens, 8 elements, 3.38 to 8.34 mm, f/1.255 to 2.372

- lens: US9146389B2/embodiment-1
- source: US9146389B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.38 to 8.34
- f_number: 1.255 to 2.372
- half_field_deg: 37.7005 to 13.002
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hanwha Techwin Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 4
aspheric surfaces. The focal length is 3.38 to 8.34 mm at f/1.255 to 2.372, with a half field of
37.7005 to 13.002 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 3.38 | 1.255 | 37.7005 | 7.423 | 8.131 | 5.775 | 0.021088 |
| 2 | 8.34 | 2.372 | 13.002 | 2.378 | 0.601 | 13.305 | -0.005091 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.044 | 0.75 | 1.910822 / 35.25 | element 1 |
| 2 | 6.876 | 6.98 | air |  |
| 3 | -19.67 | 0.89 | 1.6131 / 44.3607 | element 2 |
| 4 | 11.335 | 2.12 | 1.945945 / 17.9843 | element 3 |
| 5 | 49.006 | d5 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | infinity | 0.145 | 1.523 / 57.2 |  |
| 8 | infinity | d8 | air |  |
| 9 | 9.485 | 3.13 | 1.618806 / 63.8554 | element 4, asphere |
| 10 | 134.619 | 0.15 | air | asphere |
| 11 | 15.933 | 4.18 | 1.496997 / 81.6084 | element 5 |
| 12 | -15.933 | 0.2 | air |  |
| 13 | infinity | 0.75 | 1.737999 / 32.2613 | element 6 |
| 14 | 5.231 | 3.77 | 1.496997 / 81.6084 | element 7 |
| 15 | 33.001 | 0.49 | air |  |
| 16 | 9.014 | 3.37 | 1.618806 / 63.8554 | element 8, asphere |
| 17 | 33.357 | d17 | air | asphere |
| 18 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.125 | air |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -3.12E-05 | -9.26E-07 | 2.36E-08 | -4.59E-10 |
| 10 | 0 | 2.73E-04 | 1.26E-06 |  |  |
| 16 | 0 | 1.47E-04 | -2.93E-06 | 1.46E-07 |  |
| 17 | 0 | 4.84E-04 | -6.55E-06 | 2.87E-07 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.38 | mm | 0.0135 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 8.34 | mm | 0.0334 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
