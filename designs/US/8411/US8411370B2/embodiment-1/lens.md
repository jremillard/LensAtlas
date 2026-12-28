# Zoom lens, 10 elements, 4.8 to 51.78 mm, f/2.88 to 4.6

- lens: US8411370B2/embodiment-1
- source: US8411370B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 51.78
- f_number: 2.88 to 4.6
- half_field_deg: 40.63 to 4.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 10
elements and 6 aspheric surfaces. The focal length is 4.8 to 51.78 mm at f/2.88 to 4.6, with a half
field of 40.63 to 4.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.88 | 40.63 | 0.35 | 10.55 | 4.83 | 5.384 |
| 2 | 15.68 | 3.85 | 13.87 | 10.037 | 3.528 | 6.995 | 9.736 |
| 3 | 51.78 | 4.6 | 4.21 | 18.992 | 0.4 | 16.301 | 4.713 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.931 | 0.7 | 1.92286 / 20.88 | element 1 |
| 2 | 24.694 | 2.319 | 1.59282 / 68.624 | element 2 |
| 3 | 307.961 | 0.15 | air |  |
| 4 | 21.627 | 2.009 | 1.72916 / 54.674 | element 3 |
| 5 | 65.674 | d5 | air |  |
| 6 | 186.547 | 0.4 | 1.80139 / 45.45 | element 4, asphere |
| 7 | 5.402 | 2.502 | air | asphere |
| 8 | -21.5 | 0.45 | 1.8042 / 46.503 | element 5 |
| 9 | 9.637 | 0.2 | air |  |
| 10 | 8 | 1.29 | 2.0017 / 19.324 | element 6, asphere |
| 11 | 25.608 | d11 | air | asphere |
| 12 | infinity | 0 | air | stop in the patent, stop |
| 13 | 4.724 | 2.25 | 1.68893 / 31.161 | element 7, asphere |
| 14 | 12.655 | 0.75 | 1.94595 / 17.98 | element 8 |
| 15 | 4.886 | 0.355 | air |  |
| 16 | 10.394 | 1.32 | 1.618 / 63.39 | element 9 |
| 17 | -10.394 | d17 | air |  |
| 18 | 10.719 | 1.6 | 1.4971 / 81.56 | element 10, asphere |
| 19 | 50 | d19 | air |  |
| 20 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -6.77554 | 2.27088E-03 | -1.23885E-04 | 2.74355E-06 | -2.44033E-08 |
| 7 | 0 | 2.27171E-03 | 1.89868E-05 | 3.25971E-06 | -4.6772E-07 |
| 10 | 2.03508 | -2.02242E-03 | 1.24485E-04 | -8.09854E-06 | 0 |
| 11 | 0 | -1.29065E-03 | 1.04114E-04 | -6.95652E-06 | 1.16616E-07 |
| 13 | 0 | -7.93622E-04 | -5.01239E-06 | -1.30555E-06 | 0 |
| 18 | 0 | -7.14427E-05 | 2.36706E-06 | -1.836E-08 | -7.77964E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 15.68 | mm | 0.0627 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 51.78 | mm | 0.207 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
