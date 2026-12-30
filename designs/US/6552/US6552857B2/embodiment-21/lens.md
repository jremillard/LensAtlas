# Lens with several focus positions, 8 elements, 114.89 to 123.83 mm, f/2.9 to 3.1

- lens: US6552857B2/embodiment-21
- source: US6552857B2
- example: Embodiment 21 in text.md
- type: lens with several focus positions
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 114.89 to 123.83
- f_number: 2.9 to 3.1
- half_field_deg: 15.53 to 16.6
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with several focus positions by PENTAX Corporation from the patent "Soft-focus lens system".
It has 8 elements and 1 aspheric surface. The focal length is 114.89 to 123.83 mm at f/2.9 to 3.1,
with a half field of 15.53 to 16.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 123.83 | 2.9 | 15.53 | 21.62 | 17.58 | 3.29 | 59 |
| 2 | 123.35 | 2.9 | 15.67 | 21.62 | 1 | 5.54 | 73.32 |
| 3 | 114.89 | 3.1 | 16.6 | 4.17 | 23.29 | 3.29 | 59 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.233 | 6.49 | 1.618 / 63.4 | element 1 |
| 2 | -864.309 | 2.59 | air |  |
| 3 | 66.957 | 6.67 | 1.618 / 63.4 | element 2 |
| 4 | 133.151 | 2.84 | air |  |
| 5 | -688.979 | 1.5 | 1.72151 / 29.2 | element 3 |
| 6 | 117.321 | d6 | air |  |
| 7 | infinity | 3.84 | air | stop |
| 8 | -51.412 | 1.57 | 1.53172 / 48.9 | element 4 |
| 9 | 55.245 | 3.99 | air | asphere |
| 10 | -134.894 | 3.38 | 1.7725 / 49.6 | element 5 |
| 11 | -62.571 | 0.1 | air |  |
| 12 | 66.381 | 7.71 | 1.5924 / 68.3 | element 6 |
| 13 | -71.537 | d13 | air |  |
| 14 | -151.613 | 5.44 | 1.7725 / 49.6 | element 7 |
| 15 | -44.636 | d15 | air |  |
| 16 | -38.543 | 1.77 | 1.66672 / 48.3 | element 8 |
| 17 | -2464.682 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -1.1713E-06 | 2.3419E-10 | 3.0228E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 123.83 | mm | 0.495 | printed | Embodiment 21 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59 | mm | 0.74298 | printed | Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 123.35 | mm | 0.493 | printed | Embodiment 21 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73.32 | mm | 0.7401 | printed | Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 114.89 | mm | 0.46 | printed | Embodiment 21 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59 | mm | 0.68934 | printed | Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent puts the diaphragm 3.84 mm in front of its surface 7. Here it has a row of its own,
  surface 7, and the numbers of all surfaces behind it are one higher than in the patent.
- Position 1 is the normal setting. In position 2 the soft-focus group adds spherical aberration, in
  position 3 the front group bends the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
