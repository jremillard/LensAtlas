# Zoom lens, 12 elements, 5.51 to 49.971 mm, f/1.85 to 2.88

- lens: US7116489B2/example-2
- source: US7116489B2
- example: Numerical example 2, tables 5 to 7 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.51 to 49.971
- f_number: 1.85 to 2.88
- half_field_deg: 32.81 to 3.315
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 12 elements
and 5 aspheric surfaces. The focal length is 5.51 to 49.971 mm at f/1.85 to 2.88, with a half field
of 32.81 to 3.315 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d16 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.51 | 1.85 | 32.81 | 0.9 | 17.713 | 7.634 | 2.229 | 2.493 |
| 2 | 22.511 | 2.55 | 7.525 | 12.463 | 6.151 | 3.324 | 6.538 | 2.493 |
| 3 | 49.971 | 2.88 | 3.315 | 17.813 | 0.8 | 8.245 | 1.618 | 2.493 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.129 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 24.1049 | 2.787 | 1.755 / 52.3 | element 2 |
| 3 | 561.1862 | 0.2 | air |  |
| 4 | 23.7975 | 1.83 | 1.8042 / 46.5 | element 3 |
| 5 | 87.2245 | d5 | air |  |
| 6 | 87.2245 | 0.4 | 1.883 / 40.8 | element 4 |
| 7 | 9.1279 | 1.719 | air |  |
| 8 | -9.856 | 0.4 | 1.835 / 43 | element 5 |
| 9 | 10.877 | 1.583 | 1.92286 / 20.9 | element 6 |
| 10 | -72.5778 | d10 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 24.4842 | 4.359 | 1.6935 / 53.4 | element 7, asphere |
| 13 | -6.9908 | 0.6 | 1.834 / 37.4 | element 8 |
| 14 | -36.6545 | d14 | air |  |
| 15 | 19.3363 | 2.719 | 1.48749 / 70.4 | element 9, asphere |
| 16 | -14.3481 | d16 | air | asphere |
| 17 | 400.6132 | 0.5 | 1.788 / 47.5 | element 10 |
| 18 | 14.0404 | 1.774 | air |  |
| 19 | 11.1111 | 3.5 | 1.6935 / 53.4 | element 11, asphere |
| 20 | -22.562 | 2.4 | air | asphere |
| 21 | -17.6972 | 0.5 | 1.92286 / 20.9 | element 12 |
| 22 | infinity | 4.192 | air |  |
| 23 | infinity | 2.05 | 1.5168 / 64.2 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -2.8791 | 1.6265E-05 | -1.5272E-06 | 8.0818E-08 | -7.6494E-10 |
| 15 | 0.8494 | -7.289E-05 | 2.5022E-06 | -4.9074E-08 | 5.5713E-10 |
| 16 | 0 | 7.9265E-05 | 1.0623E-06 | 0 | 0 |
| 19 | -5 | 4.3825E-04 | -8.2652E-06 | 1.2196E-07 | -2.1059E-09 |
| 20 | 0 | 4.9138E-05 | -2.9193E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.51 | mm | 0.022 | printed | Numerical example 2, tables 5 to 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.493 | mm | 0.02 | printed | Numerical example 2, tables 5 to 7 in text.md |
| f_2 | focal length | position 2 | 22.511 | mm | 0.09 | printed | Numerical example 2, tables 5 to 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.493 | mm | 0.02 | printed | Numerical example 2, tables 5 to 7 in text.md |
| f_3 | focal length | position 3 | 49.971 | mm | 0.2 | printed | Numerical example 2, tables 5 to 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 2.493 | mm | 0.02 | printed | Numerical example 2, tables 5 to 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind the stop (surface 11) is printed as 1.300; 1.700 is used, as in examples 1 and 3:
  with it all three focal lengths fit within 0.01 % and the image distance within 0.003 mm.
- C_8 of surface 15 is printed as "-0.49074-07", without the letter E.
- The table was read by an AI from the text of the patent and traced before it was taken.
