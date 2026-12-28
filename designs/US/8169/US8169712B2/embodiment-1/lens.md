# Zoom lens, 13 elements, 4.91 to 111.02 mm, f/2.8 to 5.91

- lens: US8169712B2/embodiment-1
- source: US8169712B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.91 to 111.02
- f_number: 2.8 to 5.91
- half_field_deg: 38.29 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and image capturing
apparatus having the same". It has 13 elements and one aspheric surface. The focal length is 4.91 to
111.02 mm at f/2.8 to 5.91, with a half field of 38.29 to 2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.91 | 2.8 | 38.29 | 0.7 | 31.56 | 10.6 | 4.18 | 0.415056 |
| 2 | 25 | 3.82 | 8.81 | 19.78 | 9.34 | 16.32 | 10.96 | 0.419926 |
| 3 | 111.02 | 5.91 | 2 | 29.77 | 1.5 | 41.57 | 3.2 | 0.391548 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.506 | 1 | 1.92286 / 20.9 | element 1 |
| 2 | 34.536 | 5.16 | 1.497 / 81.6 | element 2 |
| 3 | -233.84 | 0.15 | air |  |
| 4 | 30.774 | 2.47 | 1.60311 / 60.7 | element 3 |
| 5 | 62.692 | d5 | air |  |
| 6 | 62.692 | 0.8 | 1.90366 / 31.3 | element 4 |
| 7 | 7.522 | 4.88 | air |  |
| 8 | -21.836 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 90.485 | 0.1 | air |  |
| 10 | 16.965 | 2.16 | 1.94595 / 18 | element 6 |
| 11 | -126.186 | 0.8 | 1.83481 / 42.7 | element 7 |
| 12 | 32.276 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 9.11 | 1.94 | 1.8047 / 40.9 | element 8, asphere |
| 15 | 300 | 0.34 | air |  |
| 16 | 12.003 | 1.9 | 1.497 / 81.6 | element 9 |
| 17 | -15.625 | 0.5 | 1.8061 / 33.3 | element 10 |
| 18 | 7.236 | 0.85 | air |  |
| 19 | 28.215 | 1.63 | 1.497 / 81.6 | element 11 |
| 20 | -18.581 | d20 | air |  |
| 21 | 11.954 | 2.19 | 1.48749 / 70.4 | element 12 |
| 22 | -48.92 | 0.6 | 1.76182 / 26.6 | element 13 |
| 23 | 98.581 | d23 | air |  |
| 24 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.3 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | -0.0145836 | -5.1425E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.91 | mm | 0.0196 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 25 | mm | 0.1 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 111.02 | mm | 0.444 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
