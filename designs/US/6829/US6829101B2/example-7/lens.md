# Zoom lens, 11 elements, 6.39276 to 62.69856 mm, f/2.8312 to 3.6378

- lens: US6829101B2/example-7
- source: US6829101B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.39276 to 62.69856
- f_number: 2.8312 to 3.6378
- half_field_deg: 30.3 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and image pickup apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 6.39276 to 62.69856 mm at f/2.8312 to
3.6378, with a half field of 30.3 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.39276 | 2.8312 | 30.3 | 1 | 23.39792 | 5.07989 | 3.98154 | 4.90317 |
| 2 | 19.90291 | 3.5055 | 10.3 | 13.04307 | 11.35485 | 0.9853 | 5.27954 | 7.69977 |
| 3 | 62.69856 | 3.6378 | 3.3 | 22.19804 | 2.2 | 0.8 | 10.92973 | 2.2348 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.5895 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 30.6401 | 0.16 | air |  |
| 3 | 31.5313 | 6.15 | 1.497 / 81.54 | element 2 |
| 4 | -476.4638 | 0.15 | air |  |
| 5 | 26.4 | 4.25 | 1.618 / 63.33 | element 3 |
| 6 | 100.7281 | d6 | air |  |
| 7 | 116.611 | 1.1 | 1.883 / 40.76 | element 4 |
| 8 | 8.5804 | 4.2 | air |  |
| 9 | -22.0814 | 0.85 | 1.51823 / 58.9 | element 5 |
| 10 | 10.6621 | 3.55 | 1.84666 / 23.78 | element 6 |
| 11 | 60.064 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 6.7969 | 3.5 | 1.497 / 81.54 | element 7, asphere |
| 14 | -11.6908 | 0.8 | 1.801 / 34.97 | element 8 |
| 15 | -16.7603 | 0.2 | air |  |
| 16 | 11.5899 | 2.2 | 1.618 / 63.33 | element 9 |
| 17 | 65.8021 | 0.8 | 1.762 / 40.1 | element 10 |
| 18 | 4.9647 | d18 | air |  |
| 19 | 10.1974 | 2.9 | 1.497 / 81.54 | element 11, asphere |
| 20 | -37.6218 | d20 | air | asphere |
| 21 | infinity | 1.2 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.1 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.9699 | -1.0395E-05 | -5.3998E-07 | 5.0966E-09 | 0 |
| 19 | 0.4544 | -1.8492E-04 | -1.3019E-05 | 9.8312E-07 | -2.4051E-08 |
| 20 | 29.7574 | -1.3922E-04 | -1.3125E-05 | 1.0653E-06 | -2.2655E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.39276 | mm | 0.0256 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 19.90291 | mm | 0.0796 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 62.69856 | mm | 0.251 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
