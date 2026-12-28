# Zoom lens, 12 elements, 4.08 to 19.29 mm, f/3.6 to 6.26

- lens: US10126523B2/embodiment-5
- source: US10126523B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.08 to 19.29
- f_number: 3.6 to 6.26
- half_field_deg: 33.5 to 8.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 6 aspheric surfaces. The focal length is 4.08 to 19.29 mm at f/3.6
to 6.26, with a half field of 33.5 to 8.84 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.08 | 3.6 | 33.5 | 0.3 | 4.5 | 4.79 | 2.57 | 1.42 |
| 2 | 9.03 | 4.9 | 18.39 | 3.21 | 2.36 | 1.98 | 2.22 | 3.81 |
| 3 | 19.29 | 6.26 | 8.84 | 6.12 | 0.3 | 0.1 | 0.87 | 6.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.169 | 0.3 | 2.00069 / 25.5 | element 1 |
| 2 | 5.763 | 0.9 | air |  |
| 3 | infinity | 5 | 2.001 / 29.1 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 9.18 | 0.9 | 1.53775 / 74.7 | element 2 |
| 6 | 42.587 | 0.1 | air |  |
| 7 | 14 | 1.3 | 1.6779 / 54.9 | element 3, asphere |
| 8 | -9.667 | d8 | air |  |
| 9 | -6.69 | 0.3 | 1.85135 / 40.1 | element 4, asphere |
| 10 | 6.414 | 0.21 | air | asphere |
| 11 | 47.577 | 0.3 | 1.883 / 40.8 | element 5 |
| 12 | 5.429 | 0.8 | 1.89286 / 20.4 | element 6 |
| 13 | -80.039 | d13 | air |  |
| 14 | 8.493 | 0.8 | 1.4971 / 81.6 | element 7, asphere |
| 15 | -1920.83 | 0 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 8.745 | 2.1 | 1.55332 / 71.7 | element 8, asphere |
| 18 | -14.272 | 2.56 | air |  |
| 19 | 10.759 | 2.5 | 1.497 / 81.5 | element 9 |
| 20 | -4.822 | 0.3 | 2.00272 / 19.3 | element 10 |
| 21 | -10.591 | d21 | air |  |
| 22 | -14.936 | 1.7 | 1.76182 / 26.5 | element 11 |
| 23 | -4.073 | 0.3 | 1.85135 / 40.1 | element 12 |
| 24 | 20.586 | d24 | air | asphere |
| 25 | infinity | 0.25 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -4.13629E-04 | -1.2679E-05 | 4.68697E-07 |
| 9 | 0 | 1.38303E-03 | 0 | 0 |
| 10 | 0 | -7.16577E-04 | -1.56674E-04 | 3.93776E-05 |
| 14 | 0 | -6.51136E-04 | -5.94288E-05 | 8.68068E-06 |
| 17 | 0 | -2.22823E-04 | 1.6366E-05 | -6.21344E-07 |
| 24 | 0 | 6.40087E-04 | 6.4157E-05 | -6.52481E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.08 | mm | 0.0163 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.08 | mm | 0.00832 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 9.03 | mm | 0.0361 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.47 | mm | 0.0179 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 19.29 | mm | 0.0772 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.86 | mm | 0.0274 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful values** `bf_1` (calculated 2.09755), `bf_2` (calculated 4.50179): printed BF is the
  printed last spacing plus the plate in air; the paraxial focus lies 0.02-0.04 mm beyond.
