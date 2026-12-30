# Zoom lens, 8 elements, 5.0531 to 14.559 mm, f/2.8571 to 4.3824

- lens: US6995922B2/embodiment-5
- source: US6995922B2
- example: Numerical data 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.0531 to 14.559
- f_number: 2.8571 to 4.3824
- half_field_deg: 32.2 to 11.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 8 elements with 6 aspheric surfaces. The focal length is 5.0531 to 14.559
mm at f/2.8571 to 4.3824, with a half field of 32.2 to 11.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.05307 | 2.8571 | 32.2 | 1.39683 | 6.5226 | 6.17797 | 1.99996 | 1.49982 | 1.20004 |
| 2 | 8.56998 | 3.7364 | 19.1 | 3.62796 | 4.28823 | 3.16502 | 5.00758 | 1.5007 | 1.20279 |
| 3 | 14.55901 | 4.3824 | 11.5 | 6.5203 | 1.39914 | 1.39955 | 6.78212 | 1.4961 | 1.19989 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.7854 | 10.5 | 1.58423 / 30.49 | asphere |
| 2 | infinity | 0.165 | air |  |
| 3 | 7.8008 | 3 | 1.56907 / 71.3 | asphere |
| 4 | -49.142 | d4 | air |  |
| 5 | -9.3686 | 0.8 | 1.8061 / 40.92 | asphere |
| 6 | 3.8996 | 0.5 | air | asphere |
| 7 | 6.3672 | 2.1 | 1.80518 / 25.42 |  |
| 8 | -47.8945 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 10.2138 | 6.2294 | 1.6935 / 53.21 | asphere |
| 11 | -10.9309 | 0.165 | air | asphere |
| 12 | 8.6046 | 2.09 | 1.58913 / 61.14 |  |
| 13 | -99.9521 | 0.66 | 1.84666 / 23.78 |  |
| 14 | 5.1954 | d14 | air |  |
| 15 | 7.1426 | 2 | 1.51633 / 64.14 |  |
| 16 | 29.6189 | d16 | air |  |
| 17 | infinity | 1.32 | 1.51633 / 64.14 | filter or cover glass |
| 18 | infinity | 1.4795 | 1.54771 / 62.84 | filter or cover glass |
| 19 | infinity | 0.33 | air |  |
| 20 | infinity | 0.825 | 1.51633 / 64.14 | filter or cover glass |
| 21 | infinity | d21 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 5.191E-04 | -3.7399E-06 | 2.0145E-08 | 0 |
| 3 | 0 | 0 | -4.4104E-04 | -3.3553E-06 | 5.4885E-09 | 0 |
| 5 | 0 | 0 | 3.4042E-05 | 6.7454E-05 | -3.4996E-06 | 0 |
| 6 | 0 | 0 | -2.8172E-03 | 1.3308E-04 | -1.9143E-05 | 0 |
| 10 | 0 | 0 | -2.3186E-04 | -2.1538E-06 | 7.9488E-07 | 0 |
| 11 | 0 | 0 | 2.6973E-04 | 1.5248E-05 | 3.1261E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05307 | mm | 0.0202 | printed | zoom data of numerical data 5 in text.md |
| f_2 | focal length | position 2 | 8.56998 | mm | 0.0343 | printed | zoom data of numerical data 5 in text.md |
| f_3 | focal length | position 3 | 14.55901 | mm | 0.0582 | printed | zoom data of numerical data 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- Misprint corrected: A6 of surface 10 is printed "-2.1538 x 10^5", which has lost its sign. With
  -2.1538E-05 the light on the axis spreads twelve times wider than with -2.1538E-06, so the latter
  is given here.
- A8 of surface 6 is printed "-1.9143 x 10^5" and read as -1.9143E-05.
- The space behind the stop is printed as 6.1780 in the list and as the variable D9 in the zoom
  data; the zoom data are used.
- The table was read by an AI from the text of the patent and traced before it was taken.
