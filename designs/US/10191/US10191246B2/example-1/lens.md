# Zoom lens, 15 elements, 32.93 to 62.24 mm, f/4.12

- lens: US10191246B2/example-1
- source: US10191246B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.93 to 62.24
- f_number: 4.12
- half_field_deg: 39.7 to 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 5 aspheric surfaces. The focal length is 32.93 to 62.24 mm at f/4.12, with a half field
of 39.7 to 23.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d21 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 32.93 | 4.12 | 39.7 | 0.63 | 13.58 | 2.11 | 1 | 0.011744 |
| 2 | 45.27 | 4.12 | 30.5 | 7.56 | 6.61 | 3.56 | 10.85 | 0.025035 |
| 3 | 62.24 | 4.12 | 23.2 | 21.06 | 1.73 | 4.97 | 18.98 | -0.00963 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.8512 | 1.7 | 1.89286 / 20.36 | element 1 |
| 2 | 50.74 | 7.9 | 1.83481 / 42.72 | element 2 |
| 3 | 169.0838 | d3 | air |  |
| 4 | 91.2814 | 1.35 | 1.816 / 46.62 | element 3 |
| 5 | 20.581 | 0.49 | 1.51876 / 54.04 | element 4 |
| 6 | 18.5803 | 13.26 | air | asphere |
| 7 | -69.4164 | 1.24 | 1.54072 / 47.23 | element 5 |
| 8 | 34.426 | 5.38 | 1.85478 / 24.8 | element 6 |
| 9 | -196.2662 | 7.2745 | air |  |
| 10 | -39.5658 | 1.2 | 1.6393 / 44.87 | element 7 |
| 11 | -103.4169 | d11 | air |  |
| 12 | 22.2321 | 6.08 | 1.43875 / 94.66 | element 8 |
| 13 | -49.9058 | 1.9073 | air |  |
| 14 | infinity | 3.99 | air | stop |
| 15 | -162.4825 | 1.96 | 1.58313 / 59.38 | element 9, asphere |
| 16 | 263.076 | 2.52 | air | asphere |
| 17 | infinity | 1.3 | 1.69895 / 30.13 | element 10 |
| 18 | 51.9325 | 3.1846 | air |  |
| 19 | 50.4139 | 1.42 | 1.53172 / 48.84 | element 11 |
| 20 | 28.26 | 8.26 | 1.497 / 81.54 | element 12 |
| 21 | -20.8423 | d21 | air |  |
| 22 | 78.5812 | 4.85 | 1.58313 / 59.38 | element 13, asphere |
| 23 | 37.6117 | 13.42 | air | asphere |
| 24 | -17.4832 | 1.2 | 1.85026 / 32.27 | element 14 |
| 25 | -26.044 | d25 | air |  |
| 26 | -100.9926 | 5.27 | 1.91082 / 35.25 | element 15 |
| 27 | -47.4212 | 25.8035 | air |  |
| 28 | infinity | 3.25 | 1.5168 / 64.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | -0.36085393 | -3.9131873E-06 | 4.5804164E-06 | -3.1297225E-06 | 9.4449056E-07 | -1.5568669E-07 | 1.4171414E-08 | -5.7106822E-10 |
| 15 | 1.0444902 | -5.2024485E-05 | -2.7661214E-06 | 7.5084016E-07 | 1.2757E-08 | -2.0219615E-08 | 2.704283E-09 | -7.6987177E-11 |
| 16 | -5.8176737 | -8.6421047E-06 | -1.6968009E-06 | 1.3758671E-07 | 2.3656995E-07 | -4.9230907E-08 | 8.3812853E-10 | 1.1346146E-09 |
| 22 | -4.5044309 | 7.4535777E-06 | -9.1821053E-07 | -2.4598177E-08 | 2.3689478E-08 | 3.742669E-10 | -3.6042983E-10 | 1.7103438E-13 |
| 23 | -0.60980294 | 1.1844063E-05 | -2.2795946E-06 | 2.0258403E-07 | 4.9969989E-08 | -1.4814706E-08 | 1.3215336E-09 | 8.2362757E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 6 | -7.9068908E-12 | 1.1114447E-12 | 5.8869099E-14 | -8.6533992E-15 | 3.3406257E-16 | -4.5375705E-18 |
| 15 | -1.4247514E-11 | 2.249437E-12 | -3.0551706E-13 | 3.2364995E-14 | -1.7933891E-15 | 3.8285431E-17 |
| 16 | -1.7021691E-10 | 3.7163422E-12 | 1.5386536E-12 | -1.9495772E-13 | 1.0133432E-14 | -2.0715032E-16 |
| 22 | 6.4767682E-12 | -8.0354289E-13 | 4.7122771E-14 | -1.2339622E-15 | -4.4927986E-18 | 6.6243103E-19 |
| 23 | -2.5026104E-11 | 1.3313954E-12 | 6.5305118E-14 | -9.6886207E-15 | 3.6316399E-16 | -4.4122167E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.93 | mm | 0.132 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 45.27 | mm | 0.181 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 62.24 | mm | 0.249 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
