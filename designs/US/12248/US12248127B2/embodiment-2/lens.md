# Zoom lens, 12 elements, 24.719 to 43.645 mm, f/2.91

- lens: US12248127B2/embodiment-2
- source: US12248127B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.719 to 43.645
- f_number: 2.91
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and image device". It has 12 elements and
3 aspheric surfaces. The focal length is 24.719 to 43.645 mm at f/2.91. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d15 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.719 | 2.91 | not given | 23.636 | 12.6 | 2.435 | 6.108 | 13 |
| 2 | 33.901 | 2.91 | not given | 11.183 | 6.233 | 2.238 | 6.305 | 20.573 |
| 3 | 43.645 | 2.91 | not given | 3.853 | 1.737 | 2.553 | 5.99 | 26.992 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.855 | 1.6 | 1.72916 / 54.67 | element 1 |
| 2 | 22.331 | 9.3 | air |  |
| 3 | -305.021 | 1.2 | 1.497 / 81.61 | element 2 |
| 4 | 33.148 | 4.54 | air |  |
| 5 | 28.96 | 3 | 1.84666 / 23.78 | element 3 |
| 6 | 38.886 | d6 | air |  |
| 7 | 29.665 | 1 | 1.83481 / 42.72 | element 4 |
| 8 | 17.416 | 5.6 | 1.618 / 63.39 | element 5 |
| 9 | 264.044 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 35.221 | 3.9 | 1.59349 / 67 | element 6, asphere |
| 12 | 3482.55 | 0.59 | air |  |
| 13 | 32.402 | 1 | 1.64769 / 33.84 | element 7 |
| 14 | 16.844 | 7.4 | 1.497 / 81.61 | element 8 |
| 15 | -49.342 | d15 | air |  |
| 16 | 188.613 | 0.8 | 1.6968 / 55.46 | element 9 |
| 17 | 18.246 | d17 | air |  |
| 18 | 44.715 | 6.895 | 1.7725 / 49.62 | element 10 |
| 19 | -22.886 | 0.48 | air |  |
| 20 | -29.688 | 1 | 1.54814 / 45.82 | element 11 |
| 21 | 43.522 | 5.4 | air |  |
| 22 | -62.525 | 1.8 | 1.80604 / 40.74 | element 12, asphere |
| 23 | -203.845 | d23 | air | asphere |
| 24 | infinity | 2.5 | 1.5168 / 64.17 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 11 | 0 | -1.27379E-05 | -1.06984E-08 | -8.12515E-11 | 6.82657E-13 | -2.30405E-15 |
| 22 | 0 | -1.22699E-04 | 1.55487E-07 | 3.44562E-10 | -1.12741E-12 | 1.6643E-14 |
| 23 | 0 | -1.00224E-04 | 2.67618E-07 | -8.68046E-11 | 1.90506E-14 | 3.72873E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.719 | mm | 0.0989 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 33.901 | mm | 0.136 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 43.645 | mm | 0.175 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 21.633 mm at position 1: no field angle is given for it.
- Image height 21.633 mm at position 2: no field angle is given for it.
- Image height 21.633 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
