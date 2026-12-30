# Projection zoom lens with an image inside, 21 elements, 8.79 to 8.61 mm, f/2.4

- lens: US11347026B2/example-5
- source: US11347026B2
- example: Example 5, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 8.79 to 8.61
- f_number: 2.4
- half_field_deg: 58.33 to 58.86
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Canon from the patent "Imaging optical system and
image projection apparatus". It has 21 elements with 6 aspheric surfaces. The focal length is 8.79
to 8.61 mm at f/2.4, with a half field of 58.33 to 58.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 27.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d21 | d23 | d26 | d37 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.79 | 2.4 | 58.33 | 6.601 | 6.747 | 16.637 | 12.83 | 6 | 840 |
| 2 | 8.93 | 2.4 | 57.93 | 7.102 | 4.664 | 18.522 | 12.527 | 6 | 480 |
| 3 | 8.61 | 2.4 | 58.86 | 6.062 | 9.469 | 14.036 | 13.246 | 6 | 3600 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.2868 | 4 | 1.60311 / 60.64 |  |
| 2 | 31.7363 | 6.1984 | air |  |
| 3 | 66.6012 | 3.5 | 1.58313 / 59.38 | asphere |
| 4 | 16.0905 | 24.157 | air | asphere |
| 5 | -21.6111 | 2 | 1.84666 / 23.78 |  |
| 6 | 46.314 | 6 | 1.618 / 63.39 |  |
| 7 | -18.229 | 0.5 | air |  |
| 8 | 100.191 | 6 | 1.618 / 63.39 |  |
| 9 | -18 | 1.2 | 1.84666 / 23.78 |  |
| 10 | 76.7482 | 6 | 1.618 / 63.39 |  |
| 11 | -25.3834 | 24.3094 | air |  |
| 12 | 84.7006 | 7.8 | 1.89286 / 20.36 |  |
| 13 | -299.7774 | d13 | air |  |
| 14 | 34.3078 | 10 | 1.90366 / 31.31 | asphere |
| 15 | 108.5053 | 38.9335 | air |  |
| 16 | -45.8444 | 2.3 | 1.58313 / 59.38 | asphere |
| 17 | 20.8392 | 21.3611 | air | asphere |
| 18 | -54.7334 | 7 | 1.7495 / 35.33 |  |
| 19 | -34.2084 | 0.5 | air |  |
| 20 | 100.0195 | 7 | 1.744 / 44.79 |  |
| 21 | -155.0659 | d21 | air |  |
| 22 | 51.7842 | 6 | 1.48749 / 70.24 |  |
| 23 | 468.1203 | d23 | air |  |
| 24 | -75.0184 | 1.5 | 1.51633 / 64.14 |  |
| 25 | 27.5377 | 5 | 1.85478 / 24.80 |  |
| 26 | -508.4876 | d26 | air |  |
| 27 | infinity | 4.8492 | air | stop |
| 28 | -30.1359 | 1.2 | 1.84666 / 23.78 |  |
| 29 | 36.7551 | 6 | 1.48749 / 70.24 |  |
| 30 | -18.4139 | 3.1618 | air |  |
| 31 | -18.2204 | 1.2 | 1.84666 / 23.78 |  |
| 32 | 88.8761 | 6.5 | 1.48749 / 70.24 |  |
| 33 | -25.5109 | 0.5 | air |  |
| 34 | 58.4978 | 6.2486 | 1.43875 / 94.66 |  |
| 35 | -46.6421 | 21.3852 | air |  |
| 36 | 159.9421 | 6.8 | 1.90366 / 31.31 | asphere |
| 37 | -68.9764 | d37 | air |  |
| 38 | infinity | 38.5 | 1.51633 / 64.14 | plane plate |
| 39 | infinity | 19.5 | 1.84139 / 24.56 | plane plate |
| 40 | infinity | 7.0054 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.80218E-05 | -1.57241E-08 | 1.99178E-11 | -9.50319E-15 |
| 4 | -0.49769 | -2.55125E-05 | 9.10791E-08 | -2.80591E-10 | 4.55201E-14 |
| 14 | -0.385022 | -2.0758E-06 | 4.50039E-11 | -2.70885E-13 | -1.45048E-16 |
| 16 | 0 | -1.10911E-05 | -9.13527E-10 | 1.28598E-10 | -2.37027E-13 |
| 17 | 0 | -6.7761E-05 | 1.09408E-07 | -1.50355E-10 | -9.20233E-14 |
| 36 | 0 | -1.67195E-06 | -1.1073E-10 | -6.42328E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.79 | mm | 0.0352 | printed | Table 5 |
| f_2 | focal length | position 2 | 8.93 | mm | 0.0357 | printed | Table 5 |
| f_3 | focal length | position 3 | 8.61 | mm | 0.0344 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The three positions are the printed projection distances: reference, near and far.
- The table was read by an AI from the text of the patent and traced before it was taken.
