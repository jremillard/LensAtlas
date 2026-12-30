# Zoom lens, 10 elements, 10.03 to 29.79 mm, f/2.77 to 2.84

- lens: US5969879A/embodiment-1
- source: US5969879A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.03 to 29.79
- f_number: 2.77 to 2.84
- half_field_deg: 29.01 to 10.57
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
10 elements and 1 aspheric surface. The focal length is 10.03 to 29.79 mm at f/2.77 to 2.84, with a
half field of 29.01 to 10.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.03 | 2.77 | 29.01 | 1.573 | 15.183 | 7.935 | 5.784 | 6 |
| 2 | 20.045 | not given | 15.51 | 10.41 | 6.345 | 6.078 | 7.643 | 6 |
| 3 | 29.79 | 2.84 | 10.57 | 14.697 | 2.058 | 6.062 | 7.668 | 6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.16 | 1 | 1.847 / 23.8 | element 1 |
| 2 | 31.984 | 5.18 | 1.62 / 60.3 | element 2 |
| 3 | -183 | 0.1 | air |  |
| 4 | 22.207 | 3.5 | 1.62 / 60.3 | element 3 |
| 5 | 49.495 | d5 | air |  |
| 6 | 144 | 0.8 | 1.757 / 47.7 | element 4 |
| 7 | 7.295 | 3.53 | air |  |
| 8 | -36.452 | 0.8 | 1.487 / 70.4 | element 5 |
| 9 | 8.268 | 2.8 | 1.806 / 33.3 | element 6 |
| 10 | 38.807 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 21.945 | 2 | 1.773 / 49.6 | element 7 |
| 13 | -13.27 | 0.77 | air |  |
| 14 | -10.427 | 0.8 | 1.717 / 29.5 | element 8 |
| 15 | -57.458 | d15 | air |  |
| 16 | 29.22 | 1.6 | 1.847 / 23.8 | element 9 |
| 17 | 12.68 | 2.8 | 1.589 / 61.3 | element 10 |
| 18 | -15.335 | d18 | air | asphere |
| 19 | infinity | 5 | 1.517 / 64.2 | filter or cover plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -5.934884 | -1.14142E-04 | 2.99227E-07 | 7.10609E-08 | -1.53597E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.03 | mm | 0.0401 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6 | mm | 0.06018 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 6 | mm | 0.006 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 29.79 | mm | 0.119 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 6 | mm | 0.17874 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The head of the table of spaces calls the first column "telephoto". Its spaces belong to the short
  focal length: with them 10.03 mm follows, and 29.79 mm with the third column.
- The table was read by an AI from the text of the patent and traced before it was taken.
