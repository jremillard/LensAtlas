# Zoom lens, 7 elements, 4.5269 to 12.88328 mm, f/2.5234 to 4.5401

- lens: US6785056B2/example-5
- source: US6785056B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5269 to 12.88328
- f_number: 2.5234 to 4.5401
- half_field_deg: 28.9 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic picture taking apparatus having a
zoom lens system". It has 7 elements and 3 aspheric surfaces. The focal length is 4.5269 to 12.88328
mm at f/2.5234 to 4.5401, with a half field of 28.9 to 11 degrees. The table gives 3 positions.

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
| 1 | 4.5269 | 2.5234 | 28.9 | 14.72422 | 2 | 1.2 |
| 2 | 8.67687 | 3.5716 | 16.05 | 5.33805 | 8.5431 | 0.6 |
| 3 | 12.88328 | 4.5401 | 11 | 1.5 | 13.63534 | 1.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1364.8623 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 7.7562 | 2.7 | air | asphere |
| 3 | 9.1332 | 1.6 | 1.84666 / 23.78 | element 2 |
| 4 | 12.6368 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 4.5764 | 1.7 | 1.8061 / 40.92 | element 3, asphere |
| 7 | -12.3191 | 0.6 | 1.84666 / 23.78 | element 4 |
| 8 | -29.2855 | 0.2 | air |  |
| 9 | 10.1774 | 0.6 | 1.84666 / 23.78 | element 5 |
| 10 | 3.2791 | d10 | air |  |
| 11 | -22.445 | 1.5 | 1.48749 / 70.23 | element 6 |
| 12 | -8.107 | d12 | air |  |
| 13 | 12.7877 | 1.5 | 1.58913 / 61.14 | element 7, asphere |
| 14 | -100 | 0.5 | air |  |
| 15 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.1975 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.2314E-04 | 8.4338E-06 | -2.1412E-07 |
| 6 | 0 | -1.299E-03 | -7.1492E-06 | -5.0874E-06 |
| 13 | 0 | -5.0625E-04 | 1.8104E-05 | -8.0922E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5269 | mm | 0.0181 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 8.67687 | mm | 0.0347 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 12.88328 | mm | 0.0515 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1975 | mm | 0.05 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.1975 | mm | 0.05 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.1975 | mm | 0.05 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces of the zoom had been taken from the row for an object at 20 cm. The rows for an object
  at infinity were put in their place; only with them the image falls on the printed image plane.
- The patent also prints the spaces for an object at 20 cm. They are not in the table here.
