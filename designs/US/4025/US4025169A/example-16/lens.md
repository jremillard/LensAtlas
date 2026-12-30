# Camera lens, 11 elements, 1 mm, f/1.03

- lens: US4025169A/example-16
- source: US4025169A
- example: Example 16 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.03
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 11 elements and 1 aspheric surface. The focal length is 1 mm at f/1.03, with a half field of
25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1254 | 0.225586 | 1.69766 | element 1 |
| 2 | 1.6774 | 0.283246 | air |  |
| 3 | 4.72183 | 0.804452 | 1.74855 | element 2 |
| 4 | -6.03608 | 0.202643 | air |  |
| 5 | 2.3043 | 0.151272 | 1.78831 | element 3 |
| 6 | 0.9263 | 0.65191 | air |  |
| 7 | -1.42395 | 1.110675 | 1.58725 | element 4 |
| 8 | -2.48132 | 0.557327 | air |  |
| 9 | 34.75847 | 0.333179 | 1.58324 | element 5, asphere |
| 10 | -4.49128 | 0.00592 | air |  |
| 11 | 2.21649 | 0.818633 | 1.66838 | element 6 |
| 12 | -15.46901 | 0.257125 | air |  |
| 13 | -40.83014 | 0.145921 | 1.71241 | element 7 |
| 14 | 1.58895 | 0.322577 | air |  |
| 15 | -23.68569 | 0.10796 | 1.80518 | element 8 |
| 16 | 1.8623 | 0.664753 | 1.6575 | element 9 |
| 17 | -5.57027 | 0.003278 | air |  |
| 18 | 4.03129 | 0.315353 | 1.71228 | element 10 |
| 19 | -6.81727 | 0.001973 | air |  |
| 20 | 2.15163 | 0.360637 | 1.70904 | element 11 |
| 21 | infinity | 1.6723 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 |
|---|---|---|
| 9 | -1 | 3.018903E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 16 in text.md |
| bf | paraxial focus from the last surface |  | 1.6723 | mm | 0.001 | printed | Example 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.970.
- Aspheres: the patent gives the sag as P = c1 H² + c2 H⁴ + c3 H⁶ + ... with c1 = 1/(2 R). That is a
  parabola (conic -1) with the terms c2, c3, ... for H⁴, H⁶, ...
- The table was read by an AI from the text of the patent and traced before it was taken.
