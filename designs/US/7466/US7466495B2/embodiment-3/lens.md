# Zoom lens, 9 elements, 5.5 to 44 mm, f/3.98 to 5.13

- lens: US7466495B2/embodiment-3
- source: US7466495B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 44
- f_number: 3.98 to 5.13
- half_field_deg: 34.55 to 4.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Image pickup apparatus and zoom lens". It has 9
elements and 6 aspheric surfaces. The focal length is 5.5 to 44 mm at f/3.98 to 5.13, with a half
field of 34.55 to 4.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 3.98 | 34.55 | 1 | 15.601 | 11.297 | 1 |
| 2 | 16.14 | 4.12 | 12.71 | 10.832 | 5.769 | 7.077 | 5.22 |
| 3 | 44 | 5.13 | 4.67 | 15.8 | 0.8 | 2.763 | 9.535 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.584 | 0.88 | 1.92286 / 20.88 | element 1 |
| 2 | 16.343 | 4.362 | air |  |
| 3 | infinity | 7.25 | 1.90366 / 31.32 |  |
| 4 | infinity | 7.25 | 1.90366 / 31.32 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 60.382 | 3 | 1.76802 / 49.24 | element 2, asphere |
| 7 | -60.165 | 0.1 | air | asphere |
| 8 | 15.789 | 2.393 | 1.618 / 63.39 | element 3 |
| 9 | 33.491 | d9 | air |  |
| 10 | 26.567 | 0.5 | 1.883 / 40.8 | element 4 |
| 11 | 7.622 | 1.8 | air |  |
| 12 | -10.096 | 0.5 | 1.72916 / 54.67 | element 5 |
| 13 | 32.374 | d13 | air |  |
| 14 | 11.108 | 1.5 | 1.5247 / 56.24 | element 6, asphere |
| 15 | -27.399 | 0.3 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 17.245 | 2.868 | 1.76802 / 49.24 | element 7, asphere |
| 18 | -21.099 | d18 | air | asphere |
| 19 | -12.219 | 1.776 | 1.84666 / 23.78 | element 8 |
| 20 | 8.771 | 1.5 | air |  |
| 21 | 14.415 | 3.003 | 1.618 / 63.39 | element 9 |
| 22 | -8.798 | 9.42 | air |  |
| 23 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.0969E-05 | 1.1481E-06 | -1.2631E-08 | 6.2319E-11 |
| 7 | 0 | -4.8486E-05 | 1.1708E-06 | -1.3377E-08 | 6.6728E-11 |
| 14 | 0 | 4.6611E-05 | -1.1984E-05 | 2.7155E-07 | 6.2792E-08 |
| 15 | 0 | 2.0486E-04 | -6.7357E-06 | -4.5839E-07 | 9.4235E-08 |
| 17 | 0 | -1.604E-04 | -2.2829E-06 | -7.6631E-07 | 5.5756E-08 |
| 18 | 0 | 2.8303E-07 | -6.5476E-06 | -2.7783E-08 | 1.5501E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 16.14 | mm | 0.0646 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 44 | mm | 0.176 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
