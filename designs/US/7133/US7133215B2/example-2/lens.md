# Zoom lens, 6 elements, 1 to 2.826 mm, f/2.88 to 5.12

- lens: US7133215B2/example-2
- source: US7133215B2
- example: Numerical example 2, tables 5 to 7 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.826
- f_number: 2.88 to 5.12
- half_field_deg: 33.415 to 12.605
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Varifocal zoom lens and camera system". It has 6
elements and 2 aspheric surfaces. The focal length is 1 to 2.826 mm at f/2.88 to 5.12, with a half
field of 33.415 to 12.605 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.88 | 33.415 | 2.369 | 1.225 | 0.3 | 0.196 |
| 2 | 1.701 | 3.73 | 20.67 | 1.079 | 2.051 | 0.3 | 0.196 |
| 3 | 2.826 | 5.12 | 12.605 | 0.346 | 3.378 | 0.3 | 0.196 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.3786 | 0.134 | 1.7725 / 49.6 | element 1 |
| 2 | 0.881 | 0.449 | air | asphere |
| 3 | 1.813 | 0.17 | 1.84666 / 23.8 | element 2 |
| 4 | 3.9849 | d4 | air |  |
| 5 | infinity | 0.013 | air | stop |
| 6 | 0.7917 | 0.429 | 1.8061 / 40.7 | element 3, asphere |
| 7 | 1.799 | 0.107 | 1.92286 / 20.9 | element 4 |
| 8 | 0.6948 | 0.077 | air |  |
| 9 | 2.2859 | 0.186 | 1.72916 / 54.7 | element 5 |
| 10 | -2.9293 | d10 | air |  |
| 11 | 2.0847 | 0.229 | 1.497 / 80.2 | element 6 |
| 12 | 87.2758 | d12 | air |  |
| 13 | infinity | 0.437 | 1.51633 / 64.2 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.987 | 2.1279E-01 | -6.147E-02 | 0 | 0 |
| 6 | -0.3942 | -6.2924E-03 | 1.2817E-01 | -4.7535E-01 | 9.4302E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical example 2, tables 5 to 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.196 | mm | 0.05 | printed | Numerical example 2, tables 5 to 7 in text.md |
| f_2 | focal length | position 2 | 1.701 | mm | 0.0068 | printed | Numerical example 2, tables 5 to 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.196 | mm | 0.05 | printed | Numerical example 2, tables 5 to 7 in text.md |
| f_3 | focal length | position 3 | 2.826 | mm | 0.0113 | printed | Numerical example 2, tables 5 to 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.196 | mm | 0.05 | printed | Numerical example 2, tables 5 to 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C_4 of surface 6 is printed with a plus sign. The light only comes together with a minus sign, at
  all three positions, so -0.0062924 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
