# Zoom lens, 11 elements, 6.46 to 31 mm, f/3.6 to 5.53

- lens: US7593629B2/example-1
- source: US7593629B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 31
- f_number: 3.6 to 5.53
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging system using
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 6.46 to 31 mm at f/3.6 to
5.53. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.6 | not given | 1 | 18.67 | 9.65 | 2.5 | 7.07 |
| 2 | 14.44 | 4.82 | not given | 9.77 | 9.9 | 3.17 | 12.95 | 3.1 |
| 3 | 31 | 5.53 | not given | 18.67 | 1 | 1 | 17.27 | 0.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 443.279 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 16.898 | 1.8 | air | asphere |
| 3 | infinity | 10.4 | 1.834 / 37.16 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 38.693 | 3 | 1.7432 / 49.34 | element 2 |
| 6 | -19.138 | d6 | air |  |
| 7 | -15.765 | 1 | 1.8061 / 40.71 | element 3 |
| 8 | 22.393 | 0.84 | air | asphere |
| 9 | -201.091 | 1 | 1.8061 / 40.92 | element 4 |
| 10 | 11.885 | 0.15 | air |  |
| 11 | 14.116 | 1.99 | 1.84666 / 23.78 | element 5 |
| 12 | -40.776 | d12 | air |  |
| 13 | infinity | 5 | air | stop |
| 14 | infinity | 5 | air |  |
| 15 | 24.015 | 3 | 1.48749 / 70.23 | element 6 |
| 16 | 122.275 | d16 | air |  |
| 17 | 13.611 | 4 | 1.48749 / 70.23 | element 7, asphere |
| 18 | -33.003 | 3.79 | air | asphere |
| 19 | 8.449 | 2 | 1.43875 / 94.93 | element 8 |
| 20 | 18.766 | 1.1 | 1.80518 / 25.43 | element 9 |
| 21 | 6.561 | d21 | air |  |
| 22 | -22.273 | 1.07 | 1.84666 / 23.78 | element 10 |
| 23 | -38.737 | 1.81 | air |  |
| 24 | 15.731 | 2.2 | 1.497 / 81.54 | element 11 |
| 25 | -27.349 | d25 | air |  |
| 26 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 27 | infinity | 0.55 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.926 | 3.65999E-05 | -1.59844E-07 | 1.04955E-08 | -1.31398E-10 |
| 8 | -2.087 | -1.70092E-04 | -3.06972E-07 | -2.40346E-08 | 7.41918E-10 |
| 17 | -0.31 | -5.25541E-05 | -7.81138E-07 | -1.09903E-08 | 0 |
| 18 | 0 | 1.68767E-05 | -1.18091E-06 | -1.08603E-08 | 1.355E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 14.44 | mm | 0.0578 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 31 | mm | 0.124 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
