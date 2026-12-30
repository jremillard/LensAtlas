# Zoom lens, 7 elements, 4.563 to 12.882 mm, f/2.7 to 4.54

- lens: US7102830B2/example-1
- source: US7102830B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.563 to 12.882
- f_number: 2.7 to 4.54
- half_field_deg: 32.9 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic imaging system". It has 7 elements
and 2 aspheric surfaces. The focal length is 4.563 to 12.882 mm at f/2.7 to 4.54, with a half field
of 32.9 to 12.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.56328 | 2.7046 | 32.9 | 12.04469 | 2.53628 | 0.92173 |
| 2 | 8.69928 | 3.6789 | 18.1 | 4.61703 | 7.84153 | 0.68996 |
| 3 | 12.88225 | 4.5389 | 12.5 | 1.5 | 12.31026 | 1.40164 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.3332 | 0.7 | 1.7432 / 49.34 | element 1 |
| 2 | 4.5702 | 1.8365 | air | asphere |
| 3 | 6.6819 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 10.1396 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 4.2027 | 2 | 1.8061 / 40.92 | element 3, asphere |
| 7 | 25 | 0.6 | 1.84666 / 23.78 | element 4 |
| 8 | 3.9717 | 0.5 | air |  |
| 9 | 11.5202 | 1.3 | 1.7725 / 49.6 | element 5 |
| 10 | -9.9597 | 0.15 | air |  |
| 11 | 8.1954 | 0.6 | 1.8061 / 40.92 | element 6 |
| 12 | 4.9446 | d12 | air |  |
| 13 | 80.8681 | 1.8 | 1.48749 / 70.23 | element 7 |
| 14 | -9.1775 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.8 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 19 | infinity | 1.2073 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -7.2606E-04 | 1.9216E-05 | -4.0279E-06 |
| 6 | 0 | -1.1754E-03 | 2.6952E-06 | -4.5961E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.56328 | mm | 0.0183 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.69928 | mm | 0.0348 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.88225 | mm | 0.0515 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
