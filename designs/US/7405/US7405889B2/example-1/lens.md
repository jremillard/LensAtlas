# Zoom lens, 5 elements, 5.9 to 11.5 mm, f/3.62 to 5

- lens: US7405889B2/example-1
- source: US7405889B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 11.5
- f_number: 3.62 to 5
- half_field_deg: 32.8 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. and Olympus Corporation from the patent "Optical system and
imaging system incorporating it". It has 5 elements and 3 aspheric surfaces. The focal length is 5.9
to 11.5 mm at f/3.62 to 5, with a half field of 32.8 to 17.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 5.9 | 3.62 | 32.8 | 7.29 | 6.56 |
| 2 | 8.2 | 4.18 | 24.1 | 3.84 | 8.37 |
| 3 | 11.5 | 5 | 17.5 | 1.3 | 10.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.835 | 1.2 | 1.8061 / 40.74 | element 1 |
| 2 | 3.773 | 1.6 | air | asphere |
| 3 | 6.842 | 1.7 | 1.84666 / 23.78 | element 2 |
| 4 | 17.434 | d4 | air |  |
| 5 | infinity | -0.2 | air | stop |
| 6 | 4.407 | 1.8 | 1.7433 / 49.33 | element 3, asphere |
| 7 | -200 | 0.8 | 1.80518 / 25.42 | element 4 |
| 8 | 5.242 | 2.76 | 1.48749 / 70.44 | element 5 |
| 9 | -26.974 | d9 | air | asphere |
| 10 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 1.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.269 | 6.23206E-03 | -3.63433E-04 | 2.22372E-05 | -6.6219E-07 |
| 6 | -3.18 | 4.24973E-03 | -1.98823E-04 | 3.04193E-05 | -2.69865E-06 |
| 9 | 0 | 4.93949E-03 | -1.3415E-04 | 1.74837E-04 | -1.48151E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.2 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 11.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
