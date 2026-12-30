# Zoom lens, 8 elements, 6.53 to 31.35 mm, f/3.48 to 5.05

- lens: US7990438B2/example-1
- source: US7990438B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.53 to 31.35
- f_number: 3.48 to 5.05
- half_field_deg: 32.545 to 6.765
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Imaging apparatus adapted to implement
electrical image restoration processing". It has 8 elements and 6 aspheric surfaces. The focal
length is 6.53 to 31.35 mm at f/3.48 to 5.05. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.53 | 3.48 | 32.545 | 0.83 | 7.76 | 3.33 | 3.57 |
| 2 | 14.29 | 4.75 | 14.875 | 4.62 | 4.82 | 8.67 | 3.05 |
| 3 | 31.35 | 5.05 | 6.765 | 9.44 | 1.68 | 9.94 | 2.74 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.941 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 10.26 | 3.33 | 1.58233 / 59.4 | element 2 |
| 3 | -45.37 | d3 | air | asphere |
| 4 | -13.175 | 0.9 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 4.18 | 0.8 | air | asphere |
| 6 | 5.674 | 2.07 | 1.94595 / 17.98 | element 4 |
| 7 | 9.459 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.39 | 1.6 | 1.51573 / 64.1 | element 5, asphere |
| 10 | -10.248 | 0.1 | air | asphere |
| 11 | 7.016 | 2 | 1.7725 / 49.6 | element 6 |
| 12 | -4.424 | 0.4 | 1.7495 / 35.28 | element 7 |
| 13 | 3.071 | d13 | air |  |
| 14 | 27.505 | 1.87 | 1.7433 / 49.33 | element 8, asphere |
| 15 | -21.289 | d15 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 4.12725E-05 | 6.93194E-08 | -5.03992E-09 | 4.54452E-11 | 1.7531E-11 | -1.6458E-10 | 7.61748E-12 |
| 4 | 0.232 | 3.06592E-04 | 2.98441E-05 | -1.5286E-06 | 2.61101E-08 | 1.7531E-11 | -1.6458E-10 | 7.61748E-12 |
| 5 | -0.394 | -3.8232E-04 | 7.70476E-05 | -2.22263E-06 | 6.93214E-08 | 1.7531E-11 | -1.6458E-10 | 7.61748E-12 |
| 9 | -0.234 | -9.41013E-04 | 4.11176E-05 | 4.33798E-06 | 1.94113E-06 | 1.7531E-11 | -1.6458E-10 | 7.61748E-12 |
| 10 | 0 | 1.53267E-03 | 3.70795E-05 | 2.25354E-06 | 4.16624E-06 | 1.7531E-11 | -1.6458E-10 | 7.61748E-12 |
| 14 | -187.333 | 1.10703E-03 | -7.60484E-05 | 4.34536E-06 | -8.93179E-08 | 1.7531E-11 | -1.6458E-10 | 7.61748E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.53 | mm | 0.0261 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 14.29 | mm | 0.0572 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 31.35 | mm | 0.125 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
