# Zoom lens, 12 elements, 6.44 to 48.95 mm, f/3.49 to 5.06

- lens: US7508593B2/example-3
- source: US7508593B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.44 to 48.95
- f_number: 3.49 to 5.06
- half_field_deg: 30.225 to 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Bent type zoom optical system, and imager,
information processor and electronic camera apparatus incorporating the same". It has 12 elements
and 5 aspheric surfaces. The focal length is 6.44 to 48.95 mm at f/3.49 to 5.06. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 | d17 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.44 | 3.49 | 30.225 | 0.6 | 10.95 | 14.74 | 3.85 | 10.73 |
| 2 | 17.8 | 3.8 | 11.155 | 7.4 | 4.15 | 8.4 | 11.11 | 9.74 |
| 3 | 48.95 | 5.06 | 4.12 | 11.05 | 0.5 | 0.5 | 25.76 | 3.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -149.275 | 1.2 | 1.92286 / 20.88 | element 1 |
| 2 | 27.013 | 1.56 | air |  |
| 3 | infinity | 15.4 | 1.801 / 34.97 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 71.283 | 1.87 | 1.6968 / 55.53 | element 2 |
| 6 | -106.683 | 0.2 | air |  |
| 7 | 18.326 | 3.41 | 1.6935 / 53.21 | element 3 |
| 8 | -63.16 | d8 | air | asphere |
| 9 | -36.828 | 0.9 | 1.8061 / 40.92 | element 4 |
| 10 | 7.439 | 1.21 | air | asphere |
| 11 | 25.261 | 1.29 | 1.84666 / 23.78 | element 5 |
| 12 | 62.543 | d12 | air |  |
| 13 | 21.357 | 2.07 | 1.92286 / 20.88 | element 6 |
| 14 | -49.304 | 0.5 | air |  |
| 15 | infinity | 1.12 | air | stop |
| 16 | -20.134 | 0.62 | 1.8061 / 40.92 | element 7 |
| 17 | 37.635 | d17 | air |  |
| 18 | 10.943 | 4.02 | 1.497 / 81.54 | element 8, asphere |
| 19 | -15.182 | 0.2 | air | asphere |
| 20 | 25.759 | 3.39 | 1.6968 / 55.53 | element 9 |
| 21 | -12.45 | 0.7 | 1.801 / 34.97 | element 10 |
| 22 | 17.026 | d22 | air |  |
| 23 | 262.044 | 0.65 | 1.801 / 34.97 | element 11 |
| 24 | 7.7 | 4.33 | 1.58913 / 61.28 | element 12 |
| 25 | -15.657 | d25 | air | asphere |
| 26 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.34641E-05 | -4.99969E-08 | -9.13795E-10 | 9.37222E-12 |
| 10 | 0 | -4.46866E-04 | -4.68857E-06 | 2.24254E-07 | -7.22176E-09 |
| 18 | 0 | -1.34378E-04 | 2.28435E-06 | -1.69311E-07 | 4.13129E-09 |
| 19 | 0 | 1.01953E-04 | 2.74039E-06 | -2.06015E-07 | 5.14314E-09 |
| 25 | 0 | 1.0297E-04 | 6.54683E-08 | 3.82816E-08 | -3.22546E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.44 | mm | 0.0258 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 17.8 | mm | 0.0712 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 48.95 | mm | 0.196 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
