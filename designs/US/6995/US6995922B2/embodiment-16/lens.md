# Zoom lens, 9 elements, 3.5829 to 9.4598 mm, f/2.8627 to 4.7133

- lens: US6995922B2/embodiment-16
- source: US6995922B2
- example: Numerical data 16, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5829 to 9.4598
- f_number: 2.8627 to 4.7133
- half_field_deg: 39.7 to 15.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 9 elements with 6 aspheric surfaces. The focal length is 3.5829 to 9.4598
mm at f/2.8627 to 4.7133, with a half field of 39.7 to 15.7 degrees. The table gives 3 positions.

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
| 1 | 3.58285 | 2.8627 | 39.7 | 0.99716 | 7.82632 | 6.45682 | 1.19392 | 1.20299 | 0.89977 |
| 2 | 5.61494 | 3.3784 | 25.7 | 5.27298 | 3.54693 | 4.63452 | 3.03802 | 1.19733 | 0.88502 |
| 3 | 9.45983 | 4.7133 | 15.7 | 7.92387 | 0.89966 | 1.00008 | 6.65096 | 1.20254 | 0.89989 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.0803 | 10 | 1.68893 / 31.07 | asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 20.1047 | 2.4 | 1.8061 / 40.92 | asphere |
| 4 | -21.5717 | d4 | air |  |
| 5 | -7.8993 | 0.8 | 1.7432 / 49.34 | asphere |
| 6 | 15.6354 | 0.6 | air | asphere |
| 7 | 23.536 | 1.5 | 1.84666 / 23.78 |  |
| 8 | -38.6762 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 6.4319 | 2.7996 | 1.6935 / 53.21 | asphere |
| 11 | -15.9497 | 0.15 | air | asphere |
| 12 | 9.9957 | 1.9985 | 1.6968 / 55.53 |  |
| 13 | -20.3022 | 0.7 | 1.84666 / 23.78 |  |
| 14 | 3.9847 | d14 | air |  |
| 15 | 7.313 | 1.5 | 1.6968 / 55.53 |  |
| 16 | 14.1094 | d16 | air |  |
| 17 | 8.4585 | 2 | 1.58423 / 30.49 |  |
| 18 | infinity | 0.7 | air |  |
| 19 | infinity | 0.6 | 1.51633 / 64.14 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.8669E-04 | -5.0449E-06 | 4.935E-08 | 0 |
| 3 | 0 | -2.3237E-04 | -1.7799E-07 | 2.6664E-08 | 0 |
| 5 | 0 | 1.3138E-03 | 2.3753E-06 | 1.2445E-07 | 0 |
| 6 | 0 | 8.9175E-04 | 4.1528E-06 | 1.656E-06 | 0 |
| 10 | 0 | -2.1575E-04 | -6.6772E-06 | 5.7579E-07 | 0 |
| 11 | 0 | 6.8295E-04 | -3.6082E-06 | 7.5907E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.58285 | mm | 0.0143 | printed | zoom data of numerical data 16 in text.md |
| f_2 | focal length | position 2 | 5.61494 | mm | 0.0225 | printed | zoom data of numerical data 16 in text.md |
| f_3 | focal length | position 3 | 9.45983 | mm | 0.0378 | printed | zoom data of numerical data 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- A4 of surface 11 is printed "6.8295 x 10^4" and read as 6.8295E-04.
- The table was read by an AI from the text of the patent and traced before it was taken.
