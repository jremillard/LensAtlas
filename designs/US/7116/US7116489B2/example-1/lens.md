# Zoom lens, 12 elements, 5.51 to 49.982 mm, f/1.85 to 2.87

- lens: US7116489B2/example-1
- source: US7116489B2
- example: Numerical example 1, tables 1 to 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.51 to 49.982
- f_number: 1.85 to 2.87
- half_field_deg: 32.98 to 3.33
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 12 elements
and 5 aspheric surfaces. The focal length is 5.51 to 49.982 mm at f/1.85 to 2.87, with a half field
of 32.98 to 3.33 degrees. The table gives 3 positions.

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
| 1 | 5.51 | 1.85 | 32.98 | 0.9 | 17.239 | 7.357 | 1.6 | 2.494 |
| 2 | 22.612 | 2.23 | 7.51 | 12.305 | 5.834 | 3.239 | 5.718 | 2.494 |
| 3 | 49.982 | 2.87 | 3.33 | 17.339 | 0.8 | 7.341 | 1.616 | 2.494 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.4288 | 0.8 | 1.92286 / 20.9 | element 1 |
| 2 | 23.5646 | 2.8 | 1.755 / 52.3 | element 2 |
| 3 | 584.7989 | 0.2 | air |  |
| 4 | 23.4506 | 1.84 | 1.8042 / 46.5 | element 3 |
| 5 | 86.9721 | d5 | air |  |
| 6 | 86.9721 | 0.4 | 1.835 / 43 | element 4 |
| 7 | 8.8702 | 1.7 | air |  |
| 8 | -9.8573 | 0.4 | 1.835 / 43 | element 5 |
| 9 | 9.806 | 1.98 | 1.92286 / 20.9 | element 6 |
| 10 | -169.7152 | d10 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 21.7655 | 4.8 | 1.6935 / 53.4 | element 7, asphere |
| 13 | -6.8222 | 0.6 | 1.834 / 37.4 | element 8 |
| 14 | -36.8849 | d14 | air |  |
| 15 | 18.4649 | 2.72 | 1.48749 / 70.4 | element 9, asphere |
| 16 | -14.092 | d16 | air | asphere |
| 17 | 182.3135 | 0.5 | 1.755 / 52.3 | element 10 |
| 18 | 12.3758 | 1.872 | air |  |
| 19 | 11.1111 | 3.45 | 1.744 / 44.8 | element 11, asphere |
| 20 | -19.1626 | 1.24 | air | asphere |
| 21 | -10.7316 | 0.5 | 1.92286 / 20.9 | element 12 |
| 22 | -37.262 | 5.842 | air |  |
| 23 | infinity | 2.05 | 1.5168 / 64.2 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -1.0601 | 2.6029E-06 | -9.0498E-07 | 6.3474E-08 | -6.2466E-10 |
| 15 | 0.5676 | -7.1573E-05 | 1.6061E-06 | -4.2143E-08 | 5.1743E-10 |
| 16 | 0 | 9.7327E-05 | 3.536E-07 | 0 | 0 |
| 19 | -0.6164 | 1.1407E-04 | 1.0888E-06 | 4.485E-08 | 2.6525E-10 |
| 20 | 0 | -8.4437E-06 | 1.8646E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.51 | mm | 0.022 | printed | Numerical example 1, tables 1 to 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.494 | mm | 0.02 | printed | Numerical example 1, tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 22.612 | mm | 0.0904 | printed | Numerical example 1, tables 1 to 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.494 | mm | 0.02 | printed | Numerical example 1, tables 1 to 3 in text.md |
| f_3 | focal length | position 3 | 49.982 | mm | 0.2 | printed | Numerical example 1, tables 1 to 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 2.494 | mm | 0.02 | printed | Numerical example 1, tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
