# Zoom lens, 5 elements, 29 to 68 mm, f/5.6 to 12.5

- lens: US6297914B1/embodiment-2
- source: US6297914B1
- example: Embodiment 2, table 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 68
- f_number: 5.6 to 12.5
- half_field_deg: 35.9 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 2 aspheric surfaces. The focal length is 29 to 68 mm at f/5.6 to 12.5, with a half
field of 35.9 to 17.7 degrees. The table gives 3 positions.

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
| 1 | 29 | 5.6 | 35.9 | 7.31 | 10.69 |
| 2 | 45 | 8.5 | 25.7 | 3.87 | 25.95 |
| 3 | 68 | 12.5 | 17.7 | 1.77 | 47.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.359 | 2.4 | 1.834 / 31.3 | element 1 |
| 2 | 52.376 | 1.64 | air |  |
| 3 | 18.192 | 2.6 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 17.612 | 1.21 | air |  |
| 5 | 20.002 | 4.2 | 1.51633 / 64.1 | element 3 |
| 6 | -9.033 | 0.75 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -28 | 2.6 | 1.58547 / 29.9 | element 4, asphere |
| 9 | -14.802 | 3.17 | air |  |
| 10 | -7.503 | 1.4 | 1.83481 / 42.7 | element 5 |
| 11 | -32.248 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.747E-04 | -4.687E-06 | -1.316E-07 |
| 8 | 0 | 1.416E-04 | 2.322E-07 | 3.95E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 2, table 2, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.69 | mm | 0.174 | printed | Embodiment 2, table 2, in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | Embodiment 2, table 2, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.95 | mm | 0.27 | printed | Embodiment 2, table 2, in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Embodiment 2, table 2, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 47.9 | mm | 0.408 | printed | Embodiment 2, table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
