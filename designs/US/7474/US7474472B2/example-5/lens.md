# Zoom lens, 7 elements, 7.99 to 22.99 mm, f/1.86 to 2.84

- lens: US7474472B2/example-5
- source: US7474472B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.99 to 22.99
- f_number: 1.86 to 2.84
- half_field_deg: 7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens, and imaging system comprising the
same". It has 7 elements and 6 aspheric surfaces. The focal length is 7.99 to 22.99 mm at f/1.86 to
2.84, with a half field of 7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 7.99 | 1.86 | 7 | 16.93 | 6.36 | 1.95 | 2.95 |
| 2 | 12.35 | 2.14 | not given | 8.07 | 6.18 | 3.61 | 4.14 |
| 3 | 22.99 | 2.84 | not given | 1.1 | 14.52 | 8.43 | 1.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -145.383 | 0.9 | 1.6935 / 53.21 | element 1, asphere |
| 2 | 8.65 | 2 | 2.00069 / 25.46 | element 2 |
| 3 | 10.651 | d3 | air |  |
| 4 | 12.185 | 2.26 | 1.7432 / 49.34 | element 3, asphere |
| 5 | 81.448 | 0.8 | air | asphere |
| 6 | infinity | 0.2 | air | stop |
| 7 | 111.218 | 0.55 | 1.84666 / 23.78 | element 4 |
| 8 | 8.992 | 2.5 | 1.883 / 40.76 | element 5 |
| 9 | -45.34 | d9 | air |  |
| 10 | 11.124 | 2 | 1.6935 / 53.21 | element 6, asphere |
| 11 | 21.087 | d11 | air | asphere |
| 12 | -13.435 | 1 | 1.68893 / 31.07 | element 7 |
| 13 | -21.718 | d13 | air | asphere |
| 14 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.25228E-05 | -1.68857E-07 | 5.23426E-09 | -1.91214E-11 | -2.14972E-12 | 2.50471E-14 |
| 4 | -2.274 | -1.31273E-04 | -6.67025E-06 | 3.40034E-08 | -7.37366E-09 | 0 | 0 |
| 5 | 0 | -2.71343E-04 | -3.88226E-06 | -1.41496E-07 | -1.8E-09 | 0 | 0 |
| 10 | -2.888 | -3.04589E-04 | -1.11767E-05 | -5.04355E-07 | 0 | 0 | 0 |
| 11 | 0 | -7.15384E-04 | -1.94625E-05 | 0 | 0 | 0 | 0 |
| 13 | 0 | 8.96159E-04 | 5.87184E-06 | -2.49866E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.99 | mm | 0.032 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 12.35 | mm | 0.0494 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 22.99 | mm | 0.092 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
