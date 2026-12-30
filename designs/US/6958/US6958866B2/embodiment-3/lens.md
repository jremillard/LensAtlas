# Zoom lens, 9 elements, 38.74 to 195.45 mm, f/5.4 to 12.4

- lens: US6958866B2/embodiment-3
- source: US6958866B2
- example: Embodiment 3 (table 3) in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.74 to 195.45
- f_number: 5.4 to 12.4
- half_field_deg: 28.5 to 6.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 4
aspheric surfaces. The focal length is 38.74 to 195.45 mm at f/5.4 to 12.4, with a half field of
28.5 to 6.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 38.74 | 5.4 | 28.5 | 2.9 | 17.34 | 8.51 |
| 2 | 107.9 | 10.3 | 11.3 | 17.16 | 8.11 | 44.7 |
| 3 | 195.45 | 12.4 | 6.3 | 27.06 | 3.88 | 80.07 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.141 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -41.48 | 0.1 | air |  |
| 3 | 29.647 | 2.99 | 1.497 / 81.6 | element 2 |
| 4 | -123.071 | d4 | air |  |
| 5 | -14.515 | 1.1 | 1.804 / 46.6 | element 3 |
| 6 | 11.241 | 3.12 | 1.84666 / 23.8 | element 4 |
| 7 | -56.695 | 0.1 | air |  |
| 8 | 53.126 | 0.8 | 1.84666 / 23.8 | element 5 |
| 9 | 10.029 | 3.91 | 1.58913 / 61.2 | element 6 |
| 10 | -19.842 | 1 | air |  |
| 11 | 72.378 | 2.18 | 1.58913 / 61.2 | element 7, asphere |
| 12 | -24.5 | 1 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -42.242 | 2.38 | 1.84666 / 23.8 | element 8, asphere |
| 15 | -22.223 | 1.86 | air | asphere |
| 16 | -10.531 | 2 | 1.7725 / 49.6 | element 9 |
| 17 | 511.024 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 1.7094E-05 | 9.2005E-07 | 0 |
| 12 | 0 | -1.2206E-05 | 3.0919E-07 | 0 |
| 14 | 0 | -3.7649E-05 | -1.8384E-06 | 2.3338E-08 |
| 15 | 0 | -1.2025E-04 | -1.7439E-06 | 1.3862E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.74 | mm | 0.155 | printed | Embodiment 3 (table 3) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.51 | mm | 0.25 | printed | Embodiment 3 (table 3) in text.md |
| f_2 | focal length | position 2 | 107.9 | mm | 0.432 | printed | Embodiment 3 (table 3) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 44.7 | mm | 0.25 | printed | Embodiment 3 (table 3) in text.md |
| f_3 | focal length | position 3 | 195.45 | mm | 0.782 | printed | Embodiment 3 (table 3) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 80.07 | mm | 0.25 | printed | Embodiment 3 (table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 24.500, 42.242 and 22.223 for the radii of its surfaces 12, 13 and 14 (12, 14
  and 15 here). The minus signs are lost: only with all three negative the focal lengths and image
  distances agree with the printed ones, and the light is sharp over the whole field.
- The text puts the diaphragm 1.00 mm behind surface 12. It has its own row here, surface 13, so the
  later surfaces have one number more than in the patent. The printed space d12 (18.34, 9.11, 4.88)
  is split there.
- The table was read by an AI from the text of the patent and traced before it was taken.
