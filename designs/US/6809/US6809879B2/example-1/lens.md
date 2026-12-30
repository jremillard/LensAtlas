# Zoom lens, 6 elements, 4.52153 to 12.8938 mm, f/2.6748 to 4.5245

- lens: US6809879B2/example-1
- source: US6809879B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.52153 to 12.8938
- f_number: 2.6748 to 4.5245
- half_field_deg: 33.1 to 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 6 elements and 2 aspheric surfaces. The focal length is 4.52153 to 12.8938 mm at
f/2.6748 to 4.5245, with a half field of 33.1 to 12.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.52153 | 2.6748 | 33.1 | 13.11868 | 2.53628 | 1.4 |
| 2 | 8.69162 | 3.6906 | 18.2 | 5.07598 | 8.72101 | 0.50385 |
| 3 | 12.8938 | 4.5245 | 12.5 | 1.5 | 13.15846 | 0.9949 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.4668 | 0.7 | 1.7432 / 49.34 | element 1 |
| 2 | 5.0248 | 2 | air | asphere |
| 3 | 7.7722 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 12.83 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 3.819 | 2 | 1.8061 / 40.92 | element 3, asphere |
| 7 | 14 | 0.7 | 1.84666 / 23.78 | element 4 |
| 8 | 3.2333 | 0.4 | air |  |
| 9 | 13.6941 | 1.3 | 1.6935 / 53.21 | element 5 |
| 10 | -13.6343 | d10 | air |  |
| 11 | 41.4339 | 1.8 | 1.48749 / 70.23 | element 6 |
| 12 | -10.813 | d12 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.2098 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.4687E-04 | 7.9816E-06 | -2.0304E-06 |
| 6 | 0 | -9.5187E-04 | -4.3656E-06 | -7.0479E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.52153 | mm | 0.0181 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 8.69162 | mm | 0.0348 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.8938 | mm | 0.0516 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2098 | mm | 0.05 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2098 | mm | 0.05 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2098 | mm | 0.05 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Example 8 of the patent is the same lens with a shutter behind the second group, the stop at
  surface 6 and other filter plates.
