# Zoom lens, 12 elements, 5.51 to 49.97 mm, f/1.85 to 2.88

- lens: US7116489B2/example-3
- source: US7116489B2
- example: Numerical example 3, tables 9 to 11 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.51 to 49.97
- f_number: 1.85 to 2.88
- half_field_deg: 32.67 to 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 12 elements
and 5 aspheric surfaces. The focal length is 5.51 to 49.97 mm at f/1.85 to 2.88, with a half field
of 32.67 to 3.3 degrees. The table gives 3 positions.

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
| 1 | 5.51 | 1.85 | 32.67 | 0.9 | 17.658 | 8.061 | 2.735 | 2.494 |
| 2 | 22.513 | 2.57 | 7.515 | 12.356 | 6.202 | 3.344 | 7.452 | 2.494 |
| 3 | 49.97 | 2.88 | 3.3 | 17.758 | 0.8 | 9.674 | 1.122 | 2.494 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.2831 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 25.0792 | 2.852 | 1.755 / 52.3 | element 2 |
| 3 | 6503.5062 | 0.2 | air |  |
| 4 | 23.0951 | 1.911 | 1.8042 / 46.5 | element 3 |
| 5 | 82.1129 | d5 | air |  |
| 6 | 82.1129 | 0.4 | 1.883 / 40.8 | element 4 |
| 7 | 8.9664 | 1.755 | air |  |
| 8 | -9.7326 | 0.4 | 1.835 / 43 | element 5 |
| 9 | 11.0265 | 1.602 | 1.92286 / 20.9 | element 6 |
| 10 | -58.8098 | d10 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 22.1061 | 3.124 | 1.7433 / 49.2 | element 7, asphere |
| 13 | -8.214 | 0.6 | 1.8061 / 33.3 | element 8 |
| 14 | -87.3704 | d14 | air |  |
| 15 | 21.3761 | 2.402 | 1.48749 / 70.4 | element 9, asphere |
| 16 | -15.9699 | d16 | air | asphere |
| 17 | 77.4936 | 0.5 | 1.835 / 43 | element 10 |
| 18 | 13.072 | 1.552 | air |  |
| 19 | 10.3455 | 2.947 | 1.6935 / 53.4 | element 11, asphere |
| 20 | -24.5154 | 2.588 | air | asphere |
| 21 | -28.9543 | 0.5 | 1.92286 / 20.9 | element 12 |
| 22 | 50 | 3.255 | air |  |
| 23 | infinity | 2.05 | 1.5168 / 64.2 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -3.4095 | 9.5584E-07 | -2.4827E-06 | 1.0298E-07 | -1.478E-09 |
| 15 | 1.2205 | -7.2115E-05 | 3.7606E-06 | -8.2193E-08 | 1.1348E-09 |
| 16 | 0 | 5.652E-05 | 1.4912E-06 | 0 | 0 |
| 19 | -5 | 5.1207E-04 | -9.6104E-06 | 1.4548E-07 | -1.9913E-09 |
| 20 | 0 | 6.0733E-05 | -1.9945E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.51 | mm | 0.022 | printed | Numerical example 3, tables 9 to 11 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.494 | mm | 0.02 | printed | Numerical example 3, tables 9 to 11 in text.md |
| f_2 | focal length | position 2 | 22.513 | mm | 0.0901 | printed | Numerical example 3, tables 9 to 11 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.494 | mm | 0.02 | printed | Numerical example 3, tables 9 to 11 in text.md |
| f_3 | focal length | position 3 | 49.97 | mm | 0.2 | printed | Numerical example 3, tables 9 to 11 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 2.494 | mm | 0.02 | printed | Numerical example 3, tables 9 to 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C_6 of surface 12 is printed as -0.24827 x 10^-7; the power 10^-5 is used: with it light on the
  axis comes together (0.02 mm) at all three positions, with the printed one it misses by up to 1.4
  mm.
- The index of surface 12 is printed as 1.74430; 1.74330 is used, the index of the glass with the
  Abbe number 49.2: with it all three focal lengths fit within 0.01 % and the image distance within
  0.001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
