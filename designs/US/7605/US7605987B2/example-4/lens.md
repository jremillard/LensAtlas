# Zoom lens, 9 elements, 6.61 to 45.43 mm, f/3.39 to 4.92

- lens: US7605987B2/example-4
- source: US7605987B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.61 to 45.43
- f_number: 3.39 to 4.92
- half_field_deg: 33.38 to 4.945
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and imaging apparatus
incorporating the same". It has 9 elements and 5 aspheric surfaces. The focal length is 6.61 to
45.43 mm at f/3.39 to 4.92. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.61 | 3.39 | 33.38 | 0.51 | 15.31 | 4.18 | 5.02 |
| 2 | 17.07 | 4.26 | 12.95 | 6.16 | 7.76 | 8.58 | 6.11 |
| 3 | 45.43 | 4.92 | 4.945 | 11.11 | 0.82 | 13.41 | 3.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 21.519 | 0.15 | air |  |
| 3 | 15.856 | 3.34 | 1.6935 / 53.2 | element 2 |
| 4 | -42.74 | d4 | air | asphere |
| 5 | -21.157 | 0.9 | 1.83481 / 42.71 | element 3, asphere |
| 6 | 32.306 | 1.47 | air |  |
| 7 | -12.236 | 0.65 | 1.883 / 40.76 | element 4 |
| 8 | 10.974 | 0.32 | air |  |
| 9 | 15.031 | 1.84 | 1.94595 / 17.98 | element 5 |
| 10 | -72.029 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 4.559 | 2.45 | 1.58313 / 59.46 | element 6, asphere |
| 13 | -21.705 | 0.3 | air | asphere |
| 14 | 6.006 | 1 | 1.48749 / 70.44 | element 7 |
| 15 | 7.342 | 0.45 | 2.00069 / 25.46 | element 8 |
| 16 | 3.305 | d16 | air |  |
| 17 | 18.458 | 2.7 | 1.52542 / 55.78 | element 9, asphere |
| 18 | -18.78 | d18 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 4.16555E-05 | -5.40884E-08 | -3.7603E-10 | 4.65046E-12 | -9.13926E-10 |
| 5 | 0 | 3.6607E-04 | -3.46967E-06 | 7.73761E-08 | -3.63463E-10 | -9.13926E-10 |
| 12 | 0 | -9.01805E-04 | -1.02157E-05 | -2.50416E-06 | 2.54415E-07 | -9.13926E-10 |
| 13 | 0 | 7.34153E-04 | 1.94697E-05 | -3.89976E-06 | 6.17204E-07 | -9.13926E-10 |
| 17 | 0 | 2.00092E-04 | 1.85808E-05 | -1.39689E-06 | 5.59649E-08 | -9.13926E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.61 | mm | 0.0264 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 17.07 | mm | 0.0683 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 45.43 | mm | 0.182 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
