# Zoom lens, 9 elements, 4.6026 to 13.1995 mm, f/2.852 to 4.8074

- lens: US6995922B2/embodiment-7
- source: US6995922B2
- example: Numerical data 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6026 to 13.1995
- f_number: 2.852 to 4.8074
- half_field_deg: 33.2 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 9 elements with 7 aspheric surfaces. The focal length is 4.6026 to 13.1995
mm at f/2.852 to 4.8074, with a half field of 33.2 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.60265 | 2.852 | 33.2 | 0.99533 | 5.55453 | 6.4631 | 1.14964 | 2.40112 | 0.89976 |
| 2 | 7.79964 | 3.7014 | 19.9 | 3.39288 | 3.15642 | 3.5284 | 4.34907 | 2.13799 | 0.89807 |
| 3 | 13.19953 | 4.8074 | 11.9 | 5.65079 | 0.89912 | 0.99886 | 7.81548 | 1.19953 | 0.89973 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.5389 | 6 | 1.84666 / 23.78 | asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 7.9429 | 2.4 | 1.8061 / 40.92 | asphere |
| 4 | -16.2044 | d4 | air |  |
| 5 | -10.475 | 0.8 | 1.7432 / 49.34 | asphere |
| 6 | 5.7272 | 0.6 | air | asphere |
| 7 | 13.8244 | 1.4 | 1.84666 / 23.78 |  |
| 8 | -47.0781 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 10.0272 | 7.3544 | 1.6935 / 53.21 | asphere |
| 11 | -7.8359 | 0.15 | air | asphere |
| 12 | 17.0148 | 2.4988 | 1.51742 / 52.43 |  |
| 13 | -7.074 | 0.7 | 1.80518 / 25.42 |  |
| 14 | 6.2662 | d14 | air |  |
| 15 | 8.3747 | 2.5 | 1.48749 / 70.23 |  |
| 16 | -18.1774 | d16 | air |  |
| 17 | -141.5544 | 0.7 | 1.58423 / 30.49 | asphere |
| 18 | infinity | 0.7 | air |  |
| 19 | infinity | 0.6 | 1.54771 / 62.84 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 2.4814E-03 | -4.0712E-05 | 1.3226E-06 | 0 |
| 3 | 0 | 0 | -1.193E-03 | 5.418E-06 | 2.5464E-07 | 0 |
| 5 | 0 | 0 | -2.0881E-03 | 2.3414E-04 | -5.6282E-06 | 0 |
| 6 | 0 | 0 | -3.4938E-03 | 2.234E-04 | -5.8606E-07 | 0 |
| 10 | 0 | 0 | -4.2747E-04 | -1.1457E-05 | -3.1682E-07 | 0 |
| 11 | 0 | 0 | 3.93E-04 | -1.2046E-05 | -2.457E-09 | 0 |
| 17 | 0 | 0 | 2.4873E-03 | -1.7543E-04 | 5.7543E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.60265 | mm | 0.0184 | printed | zoom data of numerical data 7 in text.md |
| f_2 | focal length | position 2 | 7.79964 | mm | 0.0312 | printed | zoom data of numerical data 7 in text.md |
| f_3 | focal length | position 3 | 13.19953 | mm | 0.0528 | printed | zoom data of numerical data 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- Misprint corrected: A8 of surface 3 is printed -2.5464E-07. With the plus sign the picture is
  about four times sharper at the middle and tele positions, on the axis and over the field.
- In the row of surface 10 the text prints "d_10=10.0272 n_d10=7.3544": the radius is repeated and
  the thickness stands in the place of the index. Thickness 7.3544 and index 1.69350 (Abbe number
  53.21) give the printed focal lengths and back distances.
- The Abbe numbers printed 23.278 and 30.249 are 23.78 and 30.49 in the other embodiments, with the
  same indices.
- The table was read by an AI from the text of the patent and traced before it was taken.
