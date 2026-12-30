# Zoom lens, 7 elements, 5.46 to 15.8 mm, f/3.06 to 5.2

- lens: US7206138B2/example-2
- source: US7206138B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.46 to 15.8
- f_number: 3.06 to 5.2
- half_field_deg: 32.6 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system
incorporating the same". It has 7 elements and 2 aspheric surfaces. The focal length is 5.46 to 15.8
mm at f/3.06 to 5.2, with a half field of 32.6 to 11.65 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.46 | 3.06 | 32.6 | 18.14 | 2.79 | 3.11 |
| 2 | 9.28 | 3.88 | 19.55 | 8.47 | 7.06 | 2.84 |
| 3 | 15.8 | 5.2 | 11.65 | 2.35 | 13.5 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.8143 | 1 | 1.83932 / 37.16 | element 1 |
| 2 | 7.2147 | 2.9 | air |  |
| 3 | -1207.1502 | 0.97 | 1.73234 / 54.68 | element 2 |
| 4 | 13.2825 | 0.5 | air |  |
| 5 | 9.9545 | 2 | 1.79173 / 26.29 | element 3 |
| 6 | 27.4165 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 9.8326 | 3.6 | 1.58547 / 59.38 | element 4, asphere |
| 9 | -13.1652 | 0.51 | air |  |
| 10 | 11.9431 | 2.6 | 1.79196 / 47.37 | element 5 |
| 11 | -6.6465 | 0.8 | 1.67765 / 32.1 | element 6 |
| 12 | 4.5793 | d12 | air |  |
| 13 | -39.0527 | 2.2 | 1.5277 / 55.78 | element 7 |
| 14 | -7.9487 | d14 | air | asphere |
| 15 | infinity | 0.96 | 1.54979 / 62.84 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51825 / 64.14 |  |
| 18 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -7 | 3.68E-04 | -2.89E-05 | 7.08E-07 |
| 14 | 0 | 5.15E-04 | -3.11E-06 | 4.04E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.46 | mm | 0.0218 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.28 | mm | 0.0371 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 15.8 | mm | 0.0632 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
