# Zoom lens, 7 elements, 36.1 to 101.9 mm, f/4.1 to 8.2

- lens: US5539582A/table-8
- source: US5539582A
- example: Table 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 101.9
- f_number: 4.1 to 8.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 36.1 to 101.9 mm at f/4.1 to 8.2. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 36.1 | 4.1 | not given | 18.419 | 12.797 | 13.0481 |
| 2 | 60.6 | 6.1 | not given | 12.319 | 5.82 | 36.653578 |
| 3 | 101.9 | 8.2 | not given | 2.9 | 3.1 | 66.323702 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.843 | 1.1 | 1.72 / 50.31 | element 1 |
| 2 | 16.636 | 1.85 | air |  |
| 3 | 18.328 | 4 | 1.70055 / 30.11 | element 2 |
| 4 | 42.144 | d4 | air |  |
| 5 | 14.075 | 4.5 | 1.60311 / 60.74 | element 3, asphere |
| 6 | -2575.261 | 0.5 | air | asphere |
| 7 | -79.004 | 4 | 1.84666 / 23.82 | element 4 |
| 8 | 18.259 | 1.3 | air |  |
| 9 | 33.82 | 3.65 | 1.66446 / 35.84 | element 5 |
| 10 | -19.939 | 1.5 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -61.107 | 3.75 | 1.5834 / 30.23 | element 6, asphere |
| 13 | -17.994 | 2.6 | air |  |
| 14 | -12.421 | 1 | 1.7725 / 49.77 | element 7 |
| 15 | -175.424 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -9.9523E-06 | 7.228E-07 | -2.879E-08 | 5.713E-10 | -4.1301E-12 |
| 6 | 0 | 5.0891E-05 | 5.9506E-07 | -2.6495E-08 | 6.6471E-10 | -5.8689E-12 |
| 12 | 0 | 3.8417E-05 | -3.4333E-07 | 1.2401E-08 | -1.5738E-10 | 8.3719E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Table 8 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | lens table of Table 8 in text.md |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
