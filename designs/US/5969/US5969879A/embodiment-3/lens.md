# Zoom lens, 10 elements, 9.99 to 29.92 mm, f/2.81 to 2.86

- lens: US5969879A/embodiment-3
- source: US5969879A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.99 to 29.92
- f_number: 2.81 to 2.86
- half_field_deg: 29.11 to 10.53
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
10 elements and 1 aspheric surface. The focal length is 9.99 to 29.92 mm at f/2.81 to 2.86, with a
half field of 29.11 to 10.53 degrees. The table gives 3 positions.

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
| 1 | 9.99 | 2.81 | 29.11 | 4.302 | 14.877 | 4.93 | 5.763 | 5 |
| 2 | 19.951 | not given | 15.57 | 11.822 | 7.357 | 3.636 | 7.054 | 5 |
| 3 | 29.92 | 2.86 | 10.53 | 15.584 | 3.595 | 4.06 | 6.637 | 5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.11 | 1 | 1.847 / 23.8 | element 1 |
| 2 | 26.316 | 5.66 | 1.62 / 60.3 | element 2 |
| 3 | 727.639 | 0.1 | air |  |
| 4 | 24.338 | 4.04 | 1.744 / 44.9 | element 3 |
| 5 | 90.011 | d5 | air |  |
| 6 | 418.807 | 0.8 | 1.806 / 33.3 | element 4 |
| 7 | 7.258 | 3.03 | air |  |
| 8 | -24.535 | 1.03 | 1.518 / 59 | element 5 |
| 9 | 8.556 | 2.03 | 1.847 / 23.8 | element 6 |
| 10 | 54.543 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 17.457 | 2.06 | 1.774 / 49.6 | element 7 |
| 13 | -23.012 | 1.013 | air |  |
| 14 | -13.992 | 0.8 | 1.728 / 28.3 | element 8 |
| 15 | -56.548 | d15 | air |  |
| 16 | 17.785 | 1.85 | 1.847 / 23.8 | element 9 |
| 17 | 8.487 | 2.97 | 1.589 / 61.3 | element 10 |
| 18 | -17.827 | d18 | air | asphere |
| 19 | infinity | 5 | 1.517 / 64.2 | filter or cover plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -4.039091 | 4.8185E-05 | -2.42236E-06 | 1.17089E-07 | -2.11988E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.99 | mm | 0.04 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 5 | mm | 0.05994 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 5 | mm | 0.006 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 29.92 | mm | 0.12 | printed | Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 5 | mm | 0.17952 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The head of the table of spaces calls the first column "telephoto". Its spaces belong to the short
  focal length: with them 9.99 mm follows, and 29.92 mm with the third column.
- The table was read by an AI from the text of the patent and traced before it was taken.
