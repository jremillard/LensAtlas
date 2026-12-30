# Zoom lens, 6 elements, 8.16 to 23.52 mm, f/2.79 to 4.99

- lens: US7277233B2/example-5
- source: US7277233B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.16 to 23.52
- f_number: 2.79 to 4.99
- half_field_deg: 30.3 to 10.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging system incorporating
it". It has 6 elements and 4 aspheric surfaces. The focal length is 8.16 to 23.52 mm at f/2.79 to
4.99, with a half field of 30.3 to 10.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 8.16 | 2.79 | 30.3 | 18.23 | 8.33 | 3.64 |
| 2 | 12.848 | 3.36 | 19.6 | 8.47 | 12.15 | 4.36 |
| 3 | 23.52 | 4.99 | 10.75 | 2.18 | 23.83 | 3.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 294.078 | 1.2 | 1.7433 / 49.33 | element 1 |
| 2 | 6.502 | 1.8 | air | asphere |
| 3 | 10.826 | 2.57 | 1.90366 / 31.31 | element 2 |
| 4 | 27.909 | d4 | air |  |
| 5 | infinity | 0.19 | air | stop |
| 6 | 9.136 | 2.18 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -39.275 | 0.1 | air | asphere |
| 8 | 10.822 | 2.5 | 1.7725 / 49.6 | element 4 |
| 9 | -9.099 | 0.7 | 1.64769 / 33.79 | element 5 |
| 10 | 5.101 | d10 | air |  |
| 11 | 15.878 | 1.67 | 1.58313 / 59.46 | element 6 |
| 12 | -85.491 | d12 | air | asphere |
| 13 | infinity | 0.86 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.596 | -2.94826E-05 | 2.52126E-06 | -9.55661E-08 | 1.01269E-09 |
| 6 | -5.804 | 7.57126E-04 | -2.09226E-05 | 6.30687E-07 | -1.52351E-09 |
| 7 | 0 | 1.12664E-04 | 5.88091E-06 | -2.73515E-07 | 2.1048E-08 |
| 12 | 0 | 8.66591E-05 | -2.64058E-06 | 4.05681E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 12.848 | mm | 0.0514 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 23.52 | mm | 0.0941 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
