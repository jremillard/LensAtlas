# Zoom lens, 4 elements, 6.085 to 18.244 mm, f/3.15 to 5.31

- lens: US7209296B2/example-5
- source: US7209296B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.085 to 18.244
- f_number: 3.15 to 5.31
- half_field_deg: 31.7 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system
incorporating the same". It has 4 elements and 5 aspheric surfaces. The focal length is 6.085 to
18.244 mm at f/3.15 to 5.31, with a half field of 31.7 to 11.2 degrees. The table gives 3 positions.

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
| 1 | 6.0849 | 3.1477 | 31.7 | 14.7513 | 8.5302 |
| 2 | 11.8129 | 4.1606 | 17.2 | 5.0376 | 12.858 |
| 3 | 18.2441 | 5.3101 | 11.2 | 1.4 | 17.7946 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.9148 | 1 | 1.7432 / 49.34 | element 1 |
| 2 | 4.841 | 1.504 | air | asphere |
| 3 | 7.2669 | 1.7628 | 1.90366 / 31.31 | element 2 |
| 4 | 13.0583 | d4 | air |  |
| 5 | infinity | -0.3 | air | stop |
| 6 | 5.0527 | 3.9657 | 1.497 / 81.54 | element 3, asphere |
| 7 | -6.2123 | 0.226 | air | asphere |
| 8 | -14.5875 | 1 | 1.68893 / 31.08 | element 4, asphere |
| 9 | 21.9283 | d9 | air | asphere |
| 10 | infinity | 0.96 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.6 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.5047 | 1.6548E-04 | 0 | 0 |
| 6 | 0 | -9.9851E-04 | 2.1369E-05 | -1.3544E-05 |
| 7 | 0 | 3.6904E-03 | -7.9943E-04 | 3.4637E-05 |
| 8 | 0 | 4.5559E-03 | -8.0268E-04 | 2.4078E-05 |
| 9 | 3.9777 | 3.5893E-03 | -1.2648E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.0849 | mm | 0.0243 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 11.8129 | mm | 0.0473 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 18.2441 | mm | 0.073 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
