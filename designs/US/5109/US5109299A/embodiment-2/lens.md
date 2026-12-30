# Zoom lens, 7 elements, 39.332 to 73.335 mm, f/3.997 to 7.452

- lens: US5109299A/embodiment-2
- source: US5109299A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.332 to 73.335
- f_number: 3.997 to 7.452
- half_field_deg: 28.811 to 16.435
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for compact cameras, a positive front group and a negative rear group. Two
lenses are plastic, one of them with an aspheric surface. It has seven elements. The focal length is
39.33 to 73.33 mm at f/4 to f/7.45.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39.332 | 3.997 | 28.811 | 12.924 | 7.447 |
| 2 | 55.16 | not given | not given | 6.717 | 22.446 |
| 3 | 73.335 | 7.452 | 16.435 | 2.894 | 39.668 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.9351 | 2.996 | 1.56384 / 60.69 | element 1 |
| 2 | 102.4003 | 1.4236 | air |  |
| 3 | -21.1329 | 3.0186 | 1.834 / 37.16 | element 2 |
| 4 | 38.1165 | 1.1754 | air |  |
| 5 | -496.213 | 4.0961 | 1.48749 / 70.2 | element 3 |
| 6 | -16.1071 | 0.7166 | air |  |
| 7 | 35.9373 | 2.699 | 1.58267 / 46.33 | element 4 |
| 8 | -37.5401 | 1.8706 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -72.2003 | 2.9984 | 1.5005 / 56.68 | element 5 |
| 11 | -24.404 | 0.1945 | air | asphere |
| 12 | -64.1976 | 1.2972 | 1.5005 / 56.68 | element 6 |
| 13 | 109.3869 | 6.0675 | air |  |
| 14 | -12.8938 | 1.5986 | 1.7725 / 49.66 | element 7 |
| 15 | -35.006 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.8529E-05 | 7.2277E-09 | -8.1442E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.332 | mm | 0.157 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.447 | mm | 0.12 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 55.16 | mm | 0.221 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.446 | mm | 0.12 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 73.335 | mm | 0.293 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 39.668 | mm | 0.12 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric terms B, C, D are those of the powers 4, 6, 8; K = 1 in the patent means a sphere here (K
  = 0).
- The patent prints 2w = 147.13 to 122.378 degrees. These are 180 degrees minus the field, in
  reversed order: 57.62 degrees at the short and 32.87 degrees at the long end, which fits 35 mm
  film.
- The patent prints the term B of surface 11 as +0.18529 x 10^-4. With it the long end is blurred (a
  spherical aberration of 5 mm at f/7.45); with a minus sign it is as sharp as the other
  embodiments, and embodiment 3 has -0.17451 x 10^-4 on the same surface. The minus sign was lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
