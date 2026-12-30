# Zoom lens, 11 elements, 6.46 to 31 mm, f/3.57 to 4.42

- lens: US7154680B2/example-3
- source: US7154680B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 31
- f_number: 3.57 to 4.42
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging system using
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 6.46 to 31 mm at f/3.57
to 4.42. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.57 | not given | 1 | 6.69 | 10.54 | 9.83 | 1.8 |
| 2 | 13.87 | 4.36 | not given | 8.55 | 3.81 | 4.01 | 6.66 | 6.83 |
| 3 | 31 | 4.42 | not given | 16.21 | 1 | 1 | 7.54 | 4.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.483 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 18.069 | 1.8 | air | asphere |
| 3 | infinity | 9 | 1.834 / 37.16 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 31.063 | 2.8 | 1.72916 / 54.68 | element 2 |
| 6 | -17.895 | d6 | air |  |
| 7 | -18.058 | 0.8 | 1.8061 / 40.92 | element 3 |
| 8 | 5.817 | 0.81 | air | asphere |
| 9 | 11.223 | 0.97 | 1.497 / 81.54 | element 4 |
| 10 | 7.232 | 1.6 | 1.84666 / 23.78 | element 5 |
| 11 | 14.472 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 14.817 | 1.29 | 1.84666 / 23.78 | element 6 |
| 14 | 30.226 | d14 | air |  |
| 15 | 9.698 | 2.16 | 1.58313 / 59.46 | element 7, asphere |
| 16 | -23.279 | 0.81 | air | asphere |
| 17 | 20.426 | 1.87 | 1.497 / 81.54 | element 8 |
| 18 | -14.642 | 1 | 1.80518 / 25.42 | element 9 |
| 19 | 21.707 | d19 | air |  |
| 20 | 12.713 | 2.37 | 1.497 / 81.54 | element 10 |
| 21 | -11.49 | 0.5 | air |  |
| 22 | -7.663 | 0.95 | 1.804 / 46.57 | element 11 |
| 23 | -20.161 | d23 | air |  |
| 24 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 25 | infinity | 0.55 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 2.936 | 3.24925E-05 | 4.62074E-09 | 1.55496E-09 | -7.19302E-11 |
| 8 | -0.67 | -2.37774E-04 | 7.13029E-07 | -2.82712E-07 | 1.56507E-08 |
| 15 | -0.413 | -4.12802E-05 | -2.89356E-07 | -2.10358E-07 | 0 |
| 16 | 0 | 1.11835E-04 | -1.08237E-06 | -3.07602E-07 | 3.63304E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 13.87 | mm | 0.0555 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 31 | mm | 0.124 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
