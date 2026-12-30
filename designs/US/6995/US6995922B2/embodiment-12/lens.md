# Zoom lens, 9 elements, 3.5792 to 10.3082 mm, f/2.8661 to 4.7381

- lens: US6995922B2/embodiment-12
- source: US6995922B2
- example: Numerical data 12, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5792 to 10.3082
- f_number: 2.8661 to 4.7381
- half_field_deg: 39.7 to 14.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 9 elements with 6 aspheric surfaces. The focal length is 3.5792 to 10.3082
mm at f/2.8661 to 4.7381, with a half field of 39.7 to 14.5 degrees. The table gives 3 positions.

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
| 1 | 3.57923 | 2.8661 | 39.7 | 0.99493 | 7.80489 | 6.4882 | 1.19512 | 1.20075 | 0.90002 |
| 2 | 5.98995 | 3.4262 | 24 | 5.29555 | 3.49887 | 4.54211 | 3.15204 | 1.19911 | 0.89493 |
| 3 | 10.30823 | 4.7381 | 14.5 | 7.90023 | 0.89972 | 1.00154 | 6.67792 | 1.20428 | 0.90026 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.0619 | 10 | 1.68893 / 31.07 | asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 17.2821 | 2.4 | 1.8061 / 40.92 | asphere |
| 4 | -21.5319 | d4 | air |  |
| 5 | -7.7097 | 0.8 | 1.7432 / 49.34 | asphere |
| 6 | 14.4282 | 0.6 | air | asphere |
| 7 | 23.9607 | 1.5 | 1.84666 / 23.78 |  |
| 8 | -44.794 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 6.1037 | 2.8002 | 1.6935 / 53.21 | asphere |
| 11 | -16.4369 | 0.15 | air | asphere |
| 12 | 10.2395 | 1.9994 | 1.6968 / 55.53 |  |
| 13 | -17.5185 | 0.7 | 1.84666 / 23.78 |  |
| 14 | 3.8167 | d14 | air |  |
| 15 | 6.7418 | 1.5 | 1.6968 / 55.53 |  |
| 16 | 11.9475 | d16 | air |  |
| 17 | 7.8831 | 2 | 1.58423 / 30.49 |  |
| 18 | infinity | 0.7 | air |  |
| 19 | infinity | 0.6 | 1.51633 / 64.14 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 6.991E-04 | -5.32E-06 | 5.1494E-08 | 0 |
| 3 | 0 | 0 | -2.5089E-04 | 1.4153E-08 | 2.0781E-08 | 0 |
| 5 | 0 | 0 | 1.3578E-03 | 7.8893E-06 | -6.6111E-08 | 0 |
| 6 | 0 | 0 | 8.2151E-04 | 1.5236E-05 | 1.6217E-06 | 0 |
| 10 | 0 | 0 | -2.0678E-04 | -7.1539E-06 | 9.3311E-07 | 0 |
| 11 | 0 | 0 | 8.1607E-04 | -3.9364E-06 | 1.4308E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.57923 | mm | 0.0143 | printed | zoom data of numerical data 12 in text.md |
| f_2 | focal length | position 2 | 5.98995 | mm | 0.024 | printed | zoom data of numerical data 12 in text.md |
| f_3 | focal length | position 3 | 10.30823 | mm | 0.0412 | printed | zoom data of numerical data 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- Thickness 1 is printed as 1.0000. With 10.0000, the length of the prism, the printed focal lengths
  and back distances come out.
- A8 of surface 1 is printed 5.1494E-06; 5.1494E-08 is given here, as the sister embodiments 13 and
  16 (1.3E-08, 4.9E-08) and the sharpness ask for.
- The text calls surface 10 spherical in the list of surfaces, but gives aspheric terms for it; they
  are used.
- The table was read by an AI from the text of the patent and traced before it was taken.
