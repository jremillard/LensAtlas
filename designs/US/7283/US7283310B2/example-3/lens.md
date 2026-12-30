# Zoom lens, 10 elements, 7.853 to 45.985 mm, f/2.8 to 4.84

- lens: US7283310B2/example-3
- source: US7283310B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.853 to 45.985
- f_number: 2.8 to 4.84
- half_field_deg: 30.47 to 5.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and imaging system incorporating it".
It has 10 elements and 2 aspheric surfaces. The focal length is 7.853 to 45.985 mm at f/2.8 to 4.84.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7.853 | 2.8 | 30.47 | 0.8 | 20.04 | 9.33 | 2.21 |
| 2 | 15.765 | 3.18 | 15.46 | 8.8 | 8.14 | 8.6 | 6.37 |
| 3 | 45.985 | 4.84 | 5.32 | 19.39 | 1.5 | 22.68 | 2.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.986 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 16.515 | 3.8 | 1.67003 / 47.23 | element 2 |
| 3 | -244257.033 | d3 | air |  |
| 4 | 112.654 | 0.85 | 1.883 / 40.76 | element 3 |
| 5 | 9.347 | 2 | air |  |
| 6 | 18401.111 | 0.8 | 1.72916 / 54.68 | element 4 |
| 7 | 11.494 | 1.2 | air |  |
| 8 | 12.358 | 2.2 | 1.84666 / 23.78 | element 5 |
| 9 | 53.415 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 9.677 | 2.3 | 1.58313 / 59.46 | element 6, asphere |
| 12 | -25.547 | 0.1 | air | asphere |
| 13 | 5.68 | 2.3 | 1.497 / 81.54 | element 7 |
| 14 | 8.984 | 0.01 | 1.56384 / 60.67 | element 8 |
| 15 | 8.984 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | 4.272 | d16 | air |  |
| 17 | 12.94 | 2.2 | 1.497 / 81.54 | element 10 |
| 18 | -23190.917 | d18 | air |  |
| 19 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.6 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -1.239 | -6.46005E-09 | 1.85826E-08 | -2.59108E-08 |
| 12 | -4.428 | 2.79009E-10 | 3.14257E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.853 | mm | 0.0314 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 15.765 | mm | 0.0631 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 45.985 | mm | 0.184 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
