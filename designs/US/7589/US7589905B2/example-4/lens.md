# Wide-angle zoom lens, 14 elements, 20 to 24 mm, f/4.03 to f/4.43

- lens: US7589905B2/example-4
- source: US7589905B2
- example: Numerical Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20 to 24
- f_number: 4.03 to 4.43
- half_field_deg: 56.3 to 51.3
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Canon from the patent "Optical system and optical apparatus including the
same". It has 14 elements in four moving groups.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 20 | 4.03 | 56.3 | 9.29 | 6.57 | 2.22 | 52.77 |
| 2 | 22 | 4.23 | 53.7 | 6.51 | 5.38 | 2.94 | 56.02 |
| 3 | 24 | 4.43 | 51.3 | 4.39 | 3.79 | 3.7 | 58.96 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.2893 | 3.2 | 1.80518 / 25.4 | element 1 |
| 2 | 26.7895 | 6.31 | air |  |
| 3 | 39.4065 | 3.5 | 1.58312 / 59.4 | element 2 |
| 4 | 16.6215 | 9.84 | air | asphere |
| 5 | 98.023 | 7.28 | 1.65411 / 39.7 | element 3 |
| 6 | -45.6949 | 1.8 | 1.49700 / 81.5 | element 4 |
| 7 | 20.8125 | d7 | air |  |
| 8 | 248.3695 | 2.68 | 1.69894 / 30.1 | element 5 |
| 9 | -55.8964 | 1.24 | air |  |
| 10 | -26.7992 | 1.2 | 1.60311 / 60.6 | element 6 |
| 11 | 112.2228 | 0.2 | air |  |
| 12 | 27.8581 | 5.6 | 1.56732 / 42.8 | element 7 |
| 13 | -42.2473 | d13 | air |  |
| 14 | infinity | 8.97 | air | stop |
| 15 | -18.0203 | 1 | 1.83480 / 42.7 | element 8 |
| 16 | -28.9891 | 0.2 | air |  |
| 17 | 21.0709 | 3.23 | 1.59270 / 35.3 | element 9 |
| 18 | -77.2625 | 0.2 | air |  |
| 19 | 71.316 | 1 | 1.83400 / 37.2 | element 10 |
| 20 | 13.7405 | 6.9 | 1.49700 / 81.5 | element 11 |
| 21 | -26.1837 | d21 | air |  |
| 22 | -16.4391 | 1.2 | 1.83400 / 37.2 | element 12 |
| 23 | -1319.2816 | 0.15 | air |  |
| 24 | 80.3852 | 8.37 | 1.49700 / 81.5 | element 13 |
| 25 | -21.2473 | 0.15 | air |  |
| 26 | -139.1281 | 5 | 1.58312 / 59.4 | element 14 |
| 27 | -35.0542 | d27 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.689411 | -6.16803E-06 | -4.02365E-09 | 3.58952E-12 | -3.26135E-14 |
| 27 | 0 | 1.32233E-05 | 1.07894E-08 | 4.25477E-11 | -4.99818E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | lens table of Numerical Example 4 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Numerical Example 4 in text.md |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | lens table of Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind the stop (surface 14) is printed as 6.57 mm, the same number as the space before
  it at 20 mm. With it the printed total length is missed by 2.40 mm at all three positions, the
  focal lengths by 0.8 to 1.7 %, and the picture is not sharp. With 8.97 mm all of these agree, so
  8.97 mm is used here.
- Up to about 40 degrees from the axis the light is sharp. Further out it is spread over up to 0.5
  mm: an aspheric term of surface 4 may hold a misprint. No single other digit or sign repairs it,
  so the terms stay as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
