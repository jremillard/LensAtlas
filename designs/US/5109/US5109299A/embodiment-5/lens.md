# Zoom lens, 7 elements, 39.343 to 73.324 mm, f/3.997 to 7.45

- lens: US5109299A/embodiment-5
- source: US5109299A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.343 to 73.324
- f_number: 3.997 to 7.45
- half_field_deg: 28.804 to 16.438
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for compact cameras, a positive front group and a negative rear group. Two
lenses are plastic, one of them with an aspheric surface. It has seven elements. The focal length is
39.34 to 73.32 mm at f/4 to f/7.45.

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
| 1 | 39.343 | 3.997 | 28.804 | 13.289 | 7.814 |
| 2 | 53.771 | not given | not given | 7.086 | 22.275 |
| 3 | 73.324 | 7.45 | 16.438 | 2.575 | 41.875 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.4615 | 3 | 1.61272 / 58.75 | element 1 |
| 2 | 135.6113 | 1.4303 | air |  |
| 3 | -19.183 | 2.2 | 1.834 / 37.16 | element 2 |
| 4 | 46.1096 | 1 | air |  |
| 5 | -230.8738 | 4.5068 | 1.49831 / 65.03 | element 3 |
| 6 | -14.9166 | 0.15 | air |  |
| 7 | 35.9315 | 2.7 | 1.54072 / 47.2 | element 4 |
| 8 | -39.9827 | 1.5999 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -60.7536 | 3 | 1.5005 / 56.68 | element 5 |
| 11 | -21.3976 | 0.2 | air |  |
| 12 | -46.4027 | 1.35 | 1.5005 / 56.68 | element 6, asphere |
| 13 | 188.2538 | 5.6966 | air |  |
| 14 | -12.8386 | 1.6 | 1.691 / 54.84 | element 7 |
| 15 | -38.7289 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 1.3412E-05 | -2.083E-08 | 9.5091E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.343 | mm | 0.157 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.814 | mm | 0.12 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 53.771 | mm | 0.215 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.275 | mm | 0.12 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 73.324 | mm | 0.293 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 41.875 | mm | 0.12 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric terms B, C, D are those of the powers 4, 6, 8; K = 1 in the patent means a sphere here (K
  = 0).
- The patent prints 2w = 147.124 to 122.392 degrees. These are 180 degrees minus the field, in
  reversed order: 57.61 degrees at the short and 32.88 degrees at the long end, which fits 35 mm
  film.
- The table was read by an AI from the text of the patent and traced before it was taken.
