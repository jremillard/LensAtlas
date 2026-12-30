# Zoom lens, 8 elements, 5.06 to 24.25 mm, f/3.39 to 5.05

- lens: US7675690B2/example-5
- source: US7675690B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.25
- f_number: 3.39 to 5.05
- half_field_deg: 39.98 to 8.735
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.25 mm at f/3.39 to 5.05. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.39 | 39.98 | 0.65 | 12.81 | 2.79 | 2.64 |
| 2 | 12.01 | 4.97 | 17.76 | 4.6 | 4.53 | 8.13 | 3.14 |
| 3 | 24.25 | 5.05 | 8.735 | 15.76 | 1.33 | 8.51 | 2.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.159 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 34.486 | 0.1 | air |  |
| 3 | 22.651 | 2.64 | 1.76802 / 49.24 | element 2 |
| 4 | -68.862 | d4 | air | asphere |
| 5 | -22.85 | 0.87 | 1.883 / 40.76 | element 3, asphere |
| 6 | 5.672 | 1.94 | air | asphere |
| 7 | 11.112 | 2.21 | 1.94595 / 17.98 | element 4 |
| 8 | 35.757 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 4.712 | 2.61 | 1.58913 / 61.14 | element 5, asphere |
| 11 | -14.33 | 0.1 | air | asphere |
| 12 | 7.122 | 1.4 | 1.734 / 51.47 | element 6 |
| 13 | 38.362 | 0.8 | 2.00069 / 25.46 | element 7 |
| 14 | 3.667 | d14 | air |  |
| 15 | 14.436 | 2.07 | 1.7433 / 49.33 | element 8, asphere |
| 16 | -91.806 | d16 | air |  |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.4006E-05 | 4.74804E-08 | -1.12302E-09 | 6.63012E-12 |
| 5 | 0.005 | 4.0346E-04 | -7.22829E-06 | 6.48822E-08 | -8.73779E-11 |
| 6 | -0.125 | -1.79384E-04 | 1.31075E-05 | -1.16124E-06 | 8.98567E-09 |
| 10 | -0.084 | -3.51732E-04 | 2.84641E-05 | 5.84562E-06 | 4.88769E-07 |
| 11 | 0 | 1.77733E-03 | 5.54637E-05 | 1.6188E-05 | 5.93748E-07 |
| 15 | 0 | -4.8553E-05 | 2.21564E-05 | -1.01006E-06 | 1.88543E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 24.25 | mm | 0.097 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
