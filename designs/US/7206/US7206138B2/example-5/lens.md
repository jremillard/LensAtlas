# Zoom lens, 7 elements, 5.91 to 17.4 mm, f/2.95 to 5.32

- lens: US7206138B2/example-5
- source: US7206138B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.91 to 17.4
- f_number: 2.95 to 5.32
- half_field_deg: 32.4 to 12.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system
incorporating the same". It has 7 elements and 3 aspheric surfaces. The focal length is 5.91 to 17.4
mm at f/2.95 to 5.32, with a half field of 32.4 to 12.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 |
|---|---|---|---|---|---|
| 1 | 5.91 | 2.95 | 32.4 | 16.74 | 4.67 |
| 2 | 10.11 | 3.81 | 19.45 | 7.65 | 9.03 |
| 3 | 17.4 | 5.32 | 12.15 | 2.3 | 16.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.156 | 0.8 | 1.8061 / 40.92 | element 1 |
| 2 | 9.535 | 1.02 | air |  |
| 3 | 11.568 | 1 | 1.50903 / 55.88 | element 2 |
| 4 | 5.4955 | 2.41 | air | asphere |
| 5 | 9.374 | 2.09 | 1.7847 / 26.29 | element 3 |
| 6 | 17.352 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 9.7713 | 2.39 | 1.50903 / 55.88 | element 4, asphere |
| 9 | -11.63 | 0.2 | air |  |
| 10 | 4.376 | 2.04 | 1.48749 / 70.23 | element 5 |
| 11 | 8.807 | 0.8 | 1.84666 / 23.78 | element 6 |
| 12 | 3.473 | d12 | air |  |
| 13 | 113.0388 | 2.1 | 1.50903 / 55.88 | element 7, asphere |
| 14 | -11.568 | 2.58 | air |  |
| 15 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.3493 | -2.32E-04 | -6.88E-07 | -2.23E-07 |
| 8 | -5.3144 | 2.4E-04 | -1.49E-05 | 3.16E-07 |
| 13 | -5.0585 | -2.99E-04 | 6.48E-06 | -1.67E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.91 | mm | 0.0236 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 10.11 | mm | 0.0404 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 17.4 | mm | 0.0696 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
