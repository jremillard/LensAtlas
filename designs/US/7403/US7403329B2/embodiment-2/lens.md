# Zoom lens, 6 elements, 4.507 to 12.894 mm, f/2.64 to 4.54

- lens: US7403329B2/embodiment-2
- source: US7403329B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.507 to 12.894
- f_number: 2.64 to 4.54
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic imaging apparatus". It has 6 elements
and 3 aspheric surfaces. The focal length is 4.507 to 12.894 mm at f/2.64 to 4.54. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.50687 | 2.6413 | not given | 13.30618 | 1.5 | 4.74901 | 1.27824 |
| 2 | 8.69376 | 3.6209 | not given | 4.75184 | 3.08274 | 9.41971 | 1.26808 |
| 3 | 12.8939 | 4.5432 | not given | 1.5 | 2.7 | 14.70741 | 1.27439 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -150.131 | 0.7 | 1.7432 / 49.34 | element 1 |
| 2 | 4.9004 | 2.4176 | air | asphere |
| 3 | 10.7774 | 2 | 1.84666 / 23.78 | element 2 |
| 4 | 26.6528 | d4 | air |  |
| 5 | infinity | 0.8 | air |  |
| 6 | infinity | -0.1 | air | stop |
| 7 | 4.672 | 2.2 | 1.7432 / 49.34 | element 3, asphere |
| 8 | -31.5317 | 0.2 | air |  |
| 9 | 11.5148 | 0.7 | 1.84666 / 23.78 | element 4 |
| 10 | 3.5872 | d10 | air |  |
| 11 | 12.2101 | 1.2 | 1.6968 / 55.53 | element 5 |
| 12 | 60.4963 | d12 | air |  |
| 13 | 14.2283 | 1.3 | 1.7432 / 49.34 | element 6, asphere |
| 14 | infinity | 0.6 | 1.7432 / 49.34 |  |
| 15 | infinity | 0.1 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.3 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -1.0701E-03 | 5.8959E-06 | -2.3038E-06 |
| 7 | 0 | -1.0831E-03 | -2.1195E-05 | -2.0599E-06 |
| 13 | 0 | 6.5428E-07 | -4.8351E-05 | 2.5499E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.50687 | mm | 0.018 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 8.69376 | mm | 0.0348 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 12.8939 | mm | 0.0516 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
