# Zoom lens, 6 elements, 8.16 to 23.519 mm, f/2.8 to 5.04

- lens: US7277233B2/example-4
- source: US7277233B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.16 to 23.519
- f_number: 2.8 to 5.04
- half_field_deg: 30.3 to 10.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging system incorporating
it". It has 6 elements and 4 aspheric surfaces. The focal length is 8.16 to 23.519 mm at f/2.8 to
5.04, with a half field of 30.3 to 10.75 degrees. The table gives 3 positions.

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
| 1 | 8.16 | 2.8 | 30.3 | 18.94 | 8.4 | 4.07 |
| 2 | 12.899 | 3.39 | 19.55 | 8.85 | 12.43 | 4.79 |
| 3 | 23.519 | 5.04 | 10.75 | 2.66 | 24.75 | 3.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 318.32 | 1.2 | 1.76802 / 49.24 | element 1 |
| 2 | 6.577 | 1.82 | air | asphere |
| 3 | 11.349 | 2.42 | 2.082 / 30.4 | element 2 |
| 4 | 25.614 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 9.567 | 2.4 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -24.132 | 0.1 | air | asphere |
| 8 | 12.907 | 2.31 | 1.7725 / 49.6 | element 4 |
| 9 | -8.977 | 0.7 | 1.64769 / 33.79 | element 5 |
| 10 | 5.412 | d10 | air |  |
| 11 | 15.888 | 1.74 | 1.58313 / 59.46 | element 6 |
| 12 | -94.482 | d12 | air | asphere |
| 13 | infinity | 0.86 | 1.54771 / 62.84 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.629 | -3.38899E-05 | 3.12452E-06 | -1.21401E-07 | 1.36173E-09 |
| 6 | 0 | -3.78307E-04 | -8.54823E-06 | -3.2615E-07 | -1.05875E-08 |
| 7 | 0 | -5.94059E-05 | -8.00131E-06 | -2.99719E-07 | -4.82349E-09 |
| 12 | 0 | 8.69257E-05 | -2.8413E-06 | 4.77586E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12.899 | mm | 0.0516 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 23.519 | mm | 0.0941 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
