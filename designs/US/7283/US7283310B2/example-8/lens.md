# Zoom lens, 10 elements, 7.61 to 37.26 mm, f/2.8 to 4.3

- lens: US7283310B2/example-8
- source: US7283310B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.61 to 37.26
- f_number: 2.8 to 4.3
- half_field_deg: 31.1 to 6.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and imaging system incorporating it".
It has 10 elements and 2 aspheric surfaces. The focal length is 7.61 to 37.26 mm at f/2.8 to 4.3.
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
| 1 | 7.61 | 2.8 | 31.1 | 0.8 | 23.67 | 7.91 | 1.17 |
| 2 | 16.9 | 3.2 | 14.21 | 13.35 | 8.63 | 8.36 | 4.09 |
| 3 | 37.26 | 4.3 | 6.54 | 23.09 | 1.5 | 16.64 | 2.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.684 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 27.973 | 3.74 | 1.741 / 52.64 | element 2 |
| 3 | -643.282 | d3 | air |  |
| 4 | 119.597 | 0.85 | 1.883 / 40.76 | element 3 |
| 5 | 9.92 | 2.1 | air |  |
| 6 | 53.716 | 0.83 | 1.788 / 47.37 | element 4 |
| 7 | 14.713 | 1.2 | air |  |
| 8 | 13.156 | 2.2 | 1.84666 / 23.78 | element 5 |
| 9 | 39.828 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 8.405 | 2.3 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -49.248 | 0.1 | air | asphere |
| 13 | 6.781 | 2.5 | 1.497 / 81.54 | element 7 |
| 14 | 12.794 | 0.01 | 1.56384 / 60.67 | element 8 |
| 15 | 12.794 | 0.8 | 1.84666 / 23.78 | element 9 |
| 16 | 4.3 | d16 | air |  |
| 17 | 11.359 | 2.24 | 1.51633 / 64.14 | element 10 |
| 18 | 94.7262 | d18 | air |  |
| 19 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.6 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -1.9589 | 2.6247E-04 | 7.9242E-07 | -1.693E-08 |
| 12 | -7.3788 | 7.1656E-05 | 1.6614E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.61 | mm | 0.0304 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 16.9 | mm | 0.0676 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 37.26 | mm | 0.149 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
