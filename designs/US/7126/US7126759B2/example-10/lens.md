# Zoom lens, 14 elements, 17.5 to 53.4 mm, f/2.88

- lens: US7126759B2/example-10
- source: US7126759B2
- example: Example 10, table 10 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 53.4
- f_number: 2.88
- half_field_deg: 41.72 to 15.39
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 3
aspheric surfaces. The focal length is 17.5 to 53.4 mm at f/2.88, with a half field of 41.72 to
15.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 17.5 | 2.88 | 41.72 | 42.8436 | 1.35 | 19.7385 | 38.60008 |
| 2 | 31.433 | 2.88 | 24.98 | 14.8965 | 13.3293 | 14.043 | 42.86334 |
| 3 | 53.4 | 2.88 | 15.39 | 1.75 | 27.3038 | 5.5486 | 52.63636 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.1778 | 2.5 | 1.796681 / 45.37 | element 1 |
| 2 | 23.8595 | 22.2571 | air | asphere |
| 3 | -53.4452 | 1.3 | 1.49782 / 82.52 | element 2 |
| 4 | 74.5711 | 2.8345 | 1.80518 / 25.43 | element 3 |
| 5 | 251.165 | d5 | air |  |
| 6 | 144.7881 | 3.2432 | 1.6691 / 55.39 | element 4, asphere |
| 7 | -101.9877 | 0.1 | air |  |
| 8 | 115.7173 | 1 | 1.84666 / 23.78 | element 5 |
| 9 | 33.8371 | 5.6799 | 1.618 / 63.38 | element 6 |
| 10 | -316.7089 | 4.914 | air |  |
| 11 | 54.0448 | 4.9363 | 1.744429 / 49.52 | element 7, asphere |
| 12 | -201.4533 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 195.2821 | 3.6562 | 1.84666 / 23.78 | element 8 |
| 15 | -28.8371 | 1 | 1.804 / 46.58 | element 9 |
| 16 | 92.5612 | 1.9195 | air |  |
| 17 | -39.0662 | 1 | 1.804 / 46.58 | element 10 |
| 18 | 115.0637 | d18 | air |  |
| 19 | -89.5048 | 3.2808 | 1.49782 / 82.52 | element 11 |
| 20 | -27.7764 | 0.1 | air |  |
| 21 | 335.0242 | 2.6731 | 1.618 / 63.38 | element 12 |
| 22 | -64.1525 | 0.1077 | air |  |
| 23 | 49.9637 | 6.1661 | 1.49782 / 82.52 | element 13 |
| 24 | -32.4974 | 1 | 1.84666 / 23.78 | element 14 |
| 25 | -283.4287 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 4.5945E-06 | 6.6733E-10 | 7.6647E-12 | -9.799E-15 | 5.9536E-18 |
| 6 | 0 | -1.8403E-06 | -3.8975E-12 | 2.856E-12 | 0 | 0 |
| 11 | 0 | 1.397E-06 | -3.5452E-11 | -6.7107E-13 | -4.1794E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | Example 10, table 10 in text.md |
| f_2 | focal length | position 2 | 31.433 | mm | 0.126 | printed | Example 10, table 10 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | Example 10, table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The radius of surface 7 is printed as 101.9877; the minus sign is lost: this lens is biconvex in
  all the other examples, and only with -101.9877 the focal lengths fit.
- The space behind surface 10 is printed as 1.0036, which seems to be its value at the shortest
  distance: the lens group in front of it moves for focusing. For an object at infinity it must be
  4.914: this value is calculated from the printed focal lengths. With it all three focal lengths
  fit, and so do the magnifications of the lens groups that the patent prints. Examples 5, 6, 8 and
  11 print a value of this size.
- The table was read by an AI from the text of the patent and traced before it was taken.
