# Zoom lens, embodiment 1

- lens: US5739960A/embodiment-1
- source: US5739960A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.19 to 14.68
- f_number: 2.8 to 2
- half_field_deg: 17.4 to 36.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device with five lens units". It
has 13 elements and 2 aspheric surfaces. The focal length is 6.19 to 14.68 mm at f/2.8 to 2, with a
half field of 17.4 to 36.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.68 | 2.8 | 17.4 | 0.32 | 6.91 | 2.1 | 5.2 | 2.83 |
| 2 | 10.17 | not given | not given | 11.35 | 4.39 | 4.19 | 3.12 | 2.83 |
| 3 | 6.19 | 2 | 36.7 | 35.21 | 2.31 | 5.9 | 1.4 | 2.83 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.093 | 1.1 | 1.7432 / 49.3 | element 1, asphere |
| 2 | 15.866 | 6.05 | air |  |
| 3 | 123.092 | 1 | 1.7725 / 49.6 | element 2 |
| 4 | 18.627 | 2.13 | air |  |
| 5 | 21.219 | 2.8 | 1.84666 / 23.8 | element 3 |
| 6 | 36.029 | d6 | air |  |
| 7 | 21.472 | 0.7 | 1.84666 / 23.8 | element 4 |
| 8 | 12.223 | 2 | 1.7725 / 49.6 | element 5 |
| 9 | 560.166 | 0.1 | air |  |
| 10 | 17.272 | 1.3 | 1.804 / 46.6 | element 6 |
| 11 | 75.829 | d11 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | -44.705 | 1.5 | 1.80518 / 25.4 | element 7 |
| 14 | -6.706 | 0.6 | 1.72342 / 38 | element 8 |
| 15 | 16.21 | d15 | air |  |
| 16 | -5.952 | 0.6 | 1.80518 / 25.4 | element 9 |
| 17 | 33.624 | 3.5 | 1.7725 / 49.6 | element 10 |
| 18 | -8.583 | 0.1 | air |  |
| 19 | 16.058 | 2.8 | 1.7432 / 49.3 | element 11 |
| 20 | -38.957 | d20 | air | asphere |
| 21 | -40.677 | 0.8 | 1.62004 / 36.3 | element 12 |
| 22 | 24.335 | 2.9 | 1.7725 / 49.6 | element 13 |
| 23 | -25.006 | 3 | air |  |
| 24 | infinity | 4.1 | 1.51633 / 64.2 | glass block |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.38906E-05 | -2.67954E-06 | 1.24735E-07 | 6.50446E-09 | -3.7749E-10 | -1.56913E-11 | 9.79614E-13 |
| 20 | 0 | 1.30197E-04 | -7.61226E-06 | -2.2072E-07 | 4.00208E-07 | -3.82378E-08 | -2.04102E-09 | 2.87962E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.68 | mm | 0.0587 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.83 | mm | 0.08808 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 10.17 | mm | 0.0407 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.83 | mm | 0.06102 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 6.19 | mm | 0.0248 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 2.83 | mm | 0.03714 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the back focus 9.93 from the surface in front of the glass block. The value here
  is what is left behind the block.
- The patent also prints a table with the shape of both aspheric surfaces. The terms of this table
  give it to the last digit.
- The aspheric terms of odd order use the distance from the axis, which is never negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
