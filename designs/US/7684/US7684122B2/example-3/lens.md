# Zoom lens, 11 elements, 5.07 to 17.4 mm, f/3.6 to 5.1

- lens: US7684122B2/example-3
- source: US7684122B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 17.4
- f_number: 3.6 to 5.1
- half_field_deg: 40.44 to 12.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging system using the same".
It has 11 elements and 5 aspheric surfaces. The focal length is 5.07 to 17.4 mm at f/3.6 to 5.1,
with a half field of 40.44 to 12.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.6 | 40.44 | 0.6 | 10.69 | 6.15 | 1.51 |
| 2 | 9.4 | 4.3 | 22.225 | 6.76 | 4.53 | 4.3 | 3.36 |
| 3 | 17.4 | 5.1 | 12.12 | 10.79 | 0.5 | 2.05 | 5.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.193 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 10.777 | 1.9 | air |  |
| 3 | infinity | 8.4 | 2.0033 / 28.27 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 15.253 | 2.67 | 1.76802 / 49.24 | element 2, asphere |
| 6 | -22.635 | d6 | air | asphere |
| 7 | 30.598 | 0.5 | 1.883 / 40.76 | element 3 |
| 8 | 7.008 | 1.08 | air |  |
| 9 | -14.944 | 0.45 | 1.883 / 40.76 | element 4 |
| 10 | 7.893 | 1.12 | 1.92286 / 20.88 | element 5 |
| 11 | 162.059 | d11 | air |  |
| 12 | 9.6 | 1.54 | 1.62299 / 58.12 | element 6, asphere |
| 13 | -37.829 | 1 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 8.474 | 2.66 | 1.62299 / 58.12 | element 7, asphere |
| 16 | -6.619 | 0.54 | 1.92286 / 20.88 | element 8 |
| 17 | -11.728 | d17 | air |  |
| 18 | -29.689 | 0.5 | 2.0033 / 28.27 | element 9 |
| 19 | 4.379 | 2.19 | 1.51633 / 64.14 | element 10 |
| 20 | 10.038 | 0.97 | air |  |
| 21 | 12.327 | 1.8 | 1.84666 / 23.78 | element 11 |
| 22 | -68.566 | 4.01 | air |  |
| 23 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -9.87397E-05 | 1.15328E-06 | -5.49135E-08 | 6.09563E-10 |
| 6 | 0 | -4.24242E-05 | 1.40352E-06 | -6.5042E-08 | 8.57412E-10 |
| 12 | 0 | -4.72028E-04 | -8.04768E-05 | 1.12791E-05 | -7.31468E-07 |
| 13 | 0 | -3.51794E-04 | -6.56639E-05 | 9.41874E-06 | -6.46097E-07 |
| 15 | 0 | -3.87575E-04 | -1.62934E-05 | 2.60691E-06 | -1.30886E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 9.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.4 | mm | 0.0696 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
