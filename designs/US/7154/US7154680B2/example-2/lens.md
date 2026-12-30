# Zoom lens, 11 elements, 6.46 to 31 mm, f/3.55 to 5.51

- lens: US7154680B2/example-2
- source: US7154680B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 31
- f_number: 3.55 to 5.51
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging system using
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 6.46 to 31 mm at f/3.55
to 5.51. The table gives 3 positions.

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
| 1 | 6.46 | 3.55 | not given | 1 | 13.94 | 7.74 | 6.51 | 2.1 |
| 2 | 13.87 | 4.33 | not given | 8.11 | 6.83 | 3.68 | 9.87 | 2.8 |
| 3 | 31 | 5.51 | not given | 13.94 | 1 | 1 | 14.55 | 0.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.286 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 16.623 | 1.8 | air | asphere |
| 3 | infinity | 10.4 | 1.834 / 37.16 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 41.599 | 2.96 | 1.72916 / 54.68 | element 2 |
| 6 | -16.304 | d6 | air |  |
| 7 | -15.059 | 1 | 1.8061 / 40.71 | element 3 |
| 8 | 6.734 | 1.03 | air | asphere |
| 9 | 18.973 | 1.09 | 1.497 / 81.54 | element 4 |
| 10 | 15.343 | 1.63 | 1.84666 / 23.78 | element 5 |
| 11 | -68.348 | d11 | air |  |
| 12 | infinity | 0.94 | air | stop |
| 13 | 13.909 | 1.07 | 1.84666 / 23.78 | element 6 |
| 14 | 17.903 | d14 | air |  |
| 15 | 7.64 | 3.15 | 1.48749 / 70.23 | element 7, asphere |
| 16 | -13.821 | 1.3 | air | asphere |
| 17 | 17.122 | 1.72 | 1.72916 / 54.68 | element 8 |
| 18 | -108.235 | 1.83 | 1.80518 / 25.43 | element 9 |
| 19 | 5.564 | d19 | air |  |
| 20 | 11.442 | 0.81 | 1.62004 / 36.26 | element 10 |
| 21 | 7.159 | 0.56 | air |  |
| 22 | 12.564 | 2.81 | 1.497 / 81.54 | element 11 |
| 23 | -10.291 | d23 | air |  |
| 24 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 25 | infinity | 0.55 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 2.4 | 4.59578E-05 | -9.81088E-08 | 1.00772E-08 | -2.64529E-10 |
| 8 | -1.216 | -2.92326E-04 | 1.91909E-06 | 8.81161E-09 | 5.50564E-10 |
| 15 | -1.891 | 1.53592E-04 | -1.45143E-06 | -2.59228E-08 | -1.57617E-08 |
| 16 | 0 | 2.35911E-04 | -1.82835E-06 | -1.45114E-07 | -1.35956E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.87 | mm | 0.0555 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 31 | mm | 0.124 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
