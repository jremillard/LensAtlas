# Zoom lens, 4 elements, 24.71 to 46.55 mm, f/5.8 to 7

- lens: US5602676A/table-3
- source: US5602676A
- example: TABLE 3 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.71 to 46.55
- f_number: 5.8 to 7
- half_field_deg: 34.4 to 20.4
- wavelength_um: 0.5461
- reading: AI

## Description

A small zoom lens of only four lenses by Kodak for a 35 mm compact camera, 24.71 to 46.55 mm. A
positive front group stands before a negative rear group. The front lens is a weak negative lens
with two aspheric faces, made so that small errors in centering do not tilt the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 24.71 | 5.8 | 34.4 | 7.997 | 6.61 |
| 2 | 33.9 | 6.3 | 26.8 | 4.621 | 16.29 |
| 3 | 46.55 | 7 | 20.4 | 2.155 | 29.62 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.2962 | 1.85 | 1.844 / 23.8 | element 1, asphere |
| 2 | -36.27644 | 3.133 | air | asphere |
| 3 | 32.7899 | 2.647 | 1.558 / 67.3 | element 2 |
| 4 | -10.6844 | 1.25 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -15.0423 | 1.76 | 1.492 / 57.4 | element 3, asphere |
| 7 | -11.30791 | 3.342 | air | asphere |
| 8 | -7.1325 | 1.6 | 1.72 / 50.4 | element 4 |
| 9 | -23.6368 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.0406E-04 | 9.9716E-06 | -1.3814E-07 | 7.2086E-10 |
| 2 | 0 | -8.1179E-05 | 1.064E-05 | 1.6342E-08 | -2.5482E-09 |
| 6 | -14.541 | -2.1957E-04 | 9.8185E-06 | -3.9459E-08 | 0 |
| 7 | -1.461 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.71 | mm | 0.21 | printed | TABLE 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.61 | mm | 0.16 | printed | TABLE 3 in text.md |
| f_2 | focal length | position 2 | 33.9 | mm | 0.21 | printed | TABLE 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 16.29 | mm | 0.16 | printed | TABLE 3 in text.md |
| f_3 | focal length | position 3 | 46.55 | mm | 0.21 | printed | TABLE 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 29.62 | mm | 0.16 | printed | TABLE 3 in text.md |
| f1 | focal length of the front group | e line | 17.087 | mm | 0.103 | printed | TABLE 3 |
| f2 | focal length of the rear group | e line | -18.003 | mm | 0.126 | printed | TABLE 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric surfaces are printed by their curvature C; the radius here is 1/C. The indices have
  three decimals and are for the green e line, so the calculated values can be off by up to 0.5 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
