# Projection lens, 19 elements, 8.75 mm, f/2.8

- lens: US9784951B2/example-2
- source: US9784951B2
- example: Example 2, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.75
- f_number: 2.8
- half_field_deg: 57.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon from the patent "Imaging optical system utilizing a re-imaging method and
image projection apparatus including the same". It has 19 elements with 6 aspheric surfaces. The
focal length is 8.75 mm at f/2.8, with a half field of 57.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 840 from surface 1.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.901 | 4 | 1.8118 / 25.4 |  |
| 2 | 27.254 | 4.64 | air | asphere |
| 3 | 31.258 | 3.2 | 1.5852 / 59.4 | asphere |
| 4 | 10.158 | 30.7 | air | asphere |
| 5 | 610.053 | 5 | 1.8542 / 23.8 |  |
| 6 | 23.547 | 4.7 | 1.5971 / 67.7 |  |
| 7 | -16.537 | 1.06 | air |  |
| 8 | -13.418 | 1.2 | 1.8542 / 23.8 |  |
| 9 | 110.863 | 5.8 | 1.5971 / 67.7 |  |
| 10 | -19.228 | 0.96 | air |  |
| 11 | 131.346 | 9.7 | 1.4397 / 94.9 |  |
| 12 | -26.221 | 27.59 | air |  |
| 13 | 94.117 | 6.3 | 1.8155 / 22.8 |  |
| 14 | -147.45 | 0.5 | air |  |
| 15 | 29.437 | 7.8 | 1.8118 / 25.4 |  |
| 16 | 51.717 | 23.98 | air |  |
| 17 | -45.558 | 1.5 | 1.7249 / 34.7 |  |
| 18 | 42.334 | 6.74 | air |  |
| 19 | 500 | 3 | 1.6936 / 31.1 | asphere |
| 20 | 66.463 | 12.6 | air | asphere |
| 21 | -125.583 | 8.5 | 1.8542 / 23.8 |  |
| 22 | -30.36 | 4.15 | air |  |
| 23 | 47.555 | 6.1 | 1.8558 / 32.3 |  |
| 24 | -2769.749 | 23.26 | air |  |
| 25 | infinity | 7.19 | air | stop |
| 26 | -37.669 | 2.5 | 1.8558 / 32.3 |  |
| 27 | 46.02 | 4 | 1.5971 / 67.7 |  |
| 28 | -39.203 | 3.44 | air |  |
| 29 | -36.974 | 1.5 | 1.7428 / 32.3 |  |
| 30 | 21.682 | 6.8 | 1.5971 / 67.7 |  |
| 31 | -30.892 | 0.5 | air |  |
| 32 | -76000 | 2.5 | 1.5181 / 64.1 |  |
| 33 | -98.967 | 7.79 | air | asphere |
| 34 | -1088.623 | 8.8 | 1.7758 / 49.6 |  |
| 35 | -29.67 | 2.5 | air |  |
| 36 | infinity | 32 | 1.5181 / 64.1 | plane plate |
| 37 | infinity | 2 | air |  |
| 38 | infinity | 18 | 1.8119 / 25.4 | plane plate |
| 39 | infinity | 5.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.0672E-05 | -1.4531E-08 | -1.6255E-11 | 2.654E-14 | -1.6977E-17 | 0 | 0 |
| 3 | 0 | 4.0941E-05 | -8.7913E-08 | 1.1724E-10 | -2.2828E-13 | 1.8589E-16 | 0 | 0 |
| 4 | -0.69922 | -5.3674E-05 | 2.8073E-07 | -1.88E-09 | 4.1721E-12 | -7.1972E-15 | 0 | 0 |
| 19 | 0 | 4.2257E-05 | 2.2724E-08 | -1.1234E-09 | -4.9883E-12 | 9.3183E-14 | -3.9797E-16 | 5.8023E-19 |
| 20 | 0 | 7.279E-05 | -3.6838E-07 | 1.3362E-09 | -1.2455E-11 | 8.9472E-14 | -3.0403E-16 | 3.9255E-19 |
| 33 | 0 | 1.3948E-05 | 1.0937E-08 | -1.3559E-10 | 1.1651E-12 | -5.7383E-15 | 9.9706E-18 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.75 | mm | 0.035 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term D (y^10) of surface 2 is printed as -2.6540E-14. With +2.6540E-14 the
  picture is sharp over the whole field; with the minus sign it is badly blurred.
- Misprint corrected: the aspheric terms printed for surface 34 belong to surface 33. That surface
  has the mark of an aspheric surface, and the printed curvature of -1.0104E-02 is that of its
  radius, -98.967.
- The table was read by an AI from the text of the patent and traced before it was taken.
