# Zoom lens, 8 elements, 6.00491 to 14.49908 mm, f/2.8494 to 4.5331

- lens: US7177094B2/example-1
- source: US7177094B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.00491 to 14.49908
- f_number: 2.8494 to 4.5331
- half_field_deg: 32.7 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 8 elements and 3 aspheric surfaces. The focal length is 6.00491 to 14.49908 mm at
f/2.8494 to 4.5331, with a half field of 32.7 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.00491 | 2.8494 | 32.7 | 14.5976 | 1.9999 | 5.46534 |
| 2 | 9.33131 | 3.6391 | 21.4 | 7.77126 | 7.34104 | 6.96338 |
| 3 | 14.49908 | 4.5331 | 13.9 | 1.49983 | 5.91654 | 14.64643 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.8444 | 1.2 | 1.8061 / 40.92 | element 1 |
| 2 | 7.9462 | 2.9 | air |  |
| 3 | infinity | 12.5 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.41 | air |  |
| 5 | -29.2456 | 1 | 1.8061 / 40.92 | element 2 |
| 6 | 9.2661 | 1 | air | asphere |
| 7 | 15.5357 | 1.82 | 1.71736 / 29.52 | element 3 |
| 8 | -23.5495 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 8.5761 | 2.3 | 1.8061 / 40.92 | element 4, asphere |
| 11 | -36.3441 | 0.15 | air |  |
| 12 | 15.2953 | 2.7 | 1.6935 / 53.21 | element 5 |
| 13 | -15 | 0.8 | 1.80518 / 25.42 | element 6 |
| 14 | 5.3453 | d14 | air |  |
| 15 | 16.7201 | 1.6 | 1.48749 / 70.23 | element 7 |
| 16 | -486.1483 | d16 | air |  |
| 17 | 28.4526 | 1.7 | 1.58313 / 59.38 | element 8 |
| 18 | -34.4702 | 0.66 | air | asphere |
| 19 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.8 | air |  |
| 21 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.3598 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.5636E-04 | 5.2749E-06 | -2.9541E-07 | 5.5683E-09 |
| 10 | 0 | -2.3319E-04 | -9.0916E-07 | -3.8758E-08 | 0 |
| 18 | 0 | 4.8568E-04 | -3.3258E-05 | 1.7328E-06 | -3.3044E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.00491 | mm | 0.024 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 9.33131 | mm | 0.0373 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 14.49908 | mm | 0.058 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Half field: the row is labelled 2ω in the patent, but the list of symbols says "half angle of
  view", and the values fit the half angle.
