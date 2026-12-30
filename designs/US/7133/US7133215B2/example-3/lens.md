# Zoom lens, 6 elements, 1 to 2.826 mm, f/2.88 to 5.05

- lens: US7133215B2/example-3
- source: US7133215B2
- example: Numerical example 3, tables 9 to 11 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.826
- f_number: 2.88 to 5.05
- half_field_deg: 31.52 to 11.73
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Varifocal zoom lens and camera system". It has 6
elements and 2 aspheric surfaces. The focal length is 1 to 2.826 mm at f/2.88 to 5.05, with a half
field of 31.52 to 11.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 31.52 | 2.345 | 1.281 | 0.279 | 0.183 |
| 2 | 1.581 | 3.56 | 20.695 | 1.199 | 1.909 | 0.279 | 0.183 |
| 3 | 2.826 | 5.05 | 11.73 | 0.33 | 3.258 | 0.279 | 0.183 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.736 | 0.124 | 1.7725 / 49.6 | element 1 |
| 2 | 0.8326 | 0.354 | air | asphere |
| 3 | 1.5333 | 0.17 | 1.84666 / 23.8 | element 2 |
| 4 | 3.3112 | d4 | air |  |
| 5 | infinity | 0.012 | air | stop |
| 6 | 0.705 | 0.324 | 1.8061 / 40.7 | element 3, asphere |
| 7 | 1.478 | 0.1 | 1.92286 / 20.9 | element 4 |
| 8 | 0.6343 | 0.088 | air |  |
| 9 | 2.618 | 0.171 | 1.72916 / 54.7 | element 5 |
| 10 | -2.4627 | d10 | air |  |
| 11 | 2.1716 | 0.193 | 1.497 / 80.2 | element 6 |
| 12 | 82.9807 | d12 | air |  |
| 13 | infinity | 0.406 | 1.51633 / 64.2 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.837 | 2.477E-01 | -5.8783E-02 | 0 | 0 |
| 6 | -0.2459 | -5.0755E-02 | 1.5749E-01 | -1.1053E+00 | 2.361E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical example 3, tables 9 to 11 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.183 | mm | 0.05 | printed | Numerical example 3, tables 9 to 11 in text.md |
| f_2 | focal length | position 2 | 1.581 | mm | 0.00632 | printed | Numerical example 3, tables 9 to 11 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.183 | mm | 0.05 | printed | Numerical example 3, tables 9 to 11 in text.md |
| f_3 | focal length | position 3 | 2.826 | mm | 0.0113 | printed | Numerical example 3, tables 9 to 11 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.183 | mm | 0.05 | printed | Numerical example 3, tables 9 to 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C_4 of surface 6 is printed with a plus sign. The light only comes together with a minus sign, at
  all three positions, so -0.050755 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
