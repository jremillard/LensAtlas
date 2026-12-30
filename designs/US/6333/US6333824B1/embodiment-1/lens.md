# Zoom lens, 5 elements, 28.77 to 67.92 mm, f/4.65 to 10.98

- lens: US6333824B1/embodiment-1
- source: US6333824B1
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.77 to 67.92
- f_number: 4.65 to 10.98
- half_field_deg: 30.41 to 14.26
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system consisting of two lens
units". It has 5 elements and 3 aspheric surfaces. The focal length is 28.77 to 67.92 mm at f/4.65
to 10.98, with a half field of 30.41 to 14.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 28.77 | 4.65 | 30.41 | 9.53758 | 6.95973 |
| 2 | 43.99 | 7.61 | 21.31 | 4.89457 | 21.18914 |
| 3 | 67.92 | 10.98 | 14.26 | 1.8 | 43.57618 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -107.9718 | 1 | 1.7847 / 26.29 | element 1 |
| 2 | 64.1717 | 0.3 | air |  |
| 3 | 13.3407 | 1.5 | 1.69895 / 30.13 | element 2, asphere |
| 4 | 12.6075 | 2.9915 | air | asphere |
| 5 | 67.2422 | 2.8 | 1.51633 / 64.14 | element 3 |
| 6 | -8.8612 | 0.8 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -33.1951 | 2.147 | 1.57501 / 41.5 | element 4, asphere |
| 9 | -24.5356 | 4.7422 | air |  |
| 10 | -8.0474 | 1.2 | 1.72916 / 54.68 | element 5 |
| 11 | -25.0093 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.0006 | -3.7009E-04 | -1.6781E-05 | 1.8767E-09 | -4.8619E-11 |
| 4 | -0.0006 | -9.7803E-05 | -1.8403E-05 | 2.4915E-07 | -1.9281E-10 |
| 8 | -0.0676 | 1.276E-04 | 1.3528E-06 | 6.7308E-09 | -2.5092E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.77 | mm | 0.115 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.95973 | mm | 0.17262 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 43.99 | mm | 0.176 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.18914 | mm | 0.26394 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 67.92 | mm | 0.272 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.57618 | mm | 0.40752 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_4 of surface 4 is printed as -9.7803 x 10^-4 and was read as x 10^-5: only then do the rays of
  the full aperture and of the field meet, and the other embodiments have terms of this size.
- The table was read by an AI from the text of the patent and traced before it was taken.
