# Zoom lens, 14 elements, 3.86 to 215 mm, f/2.87 to 7.07

- lens: US8976271B2/example-5
- source: US8976271B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 3.86 to 215
- f_number: 2.87 to 7.07
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus".
It has 14 elements and 2 aspheric surfaces. The focal length is 3.86 to 215 mm at f/2.87 to 7.07.
The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.86 | 2.87 | not given | 0.78 | 31.86 | 19.63 | 2.01 | 5.98 | 8.08 |
| 2 | 10.55 | 5 | not given | 12.45 | 8.45 | 14.64 | 1.51 | 13.07 | 13.19 |
| 3 | 78.7 | 6 | not given | 57.12 | 4.52 | 2.19 | 3.85 | 11.05 | 26.82 |
| 4 | 215 | 7.07 | not given | 66.1 | 1.5 | 1.5 | 4.17 | 33.06 | 8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.139 | 1.8 | 1.72047 / 34.7 | element 1 |
| 2 | 46.878 | 5.4 | 1.497 / 81.5 | element 2 |
| 3 | -948.122 | 0.18 | air |  |
| 4 | 51.472 | 3.98 | 1.59282 / 68.6 | element 3 |
| 5 | 280.522 | d5 | air |  |
| 6 | 142.83 | 0.95 | 1.883 / 40.8 | element 4 |
| 7 | 9.035 | 3.88 | air |  |
| 8 | 417.772 | 0.8 | 1.804 / 46.6 | element 5 |
| 9 | 19.875 | 1.94 | air |  |
| 10 | -96.447 | 0.7 | 1.804 / 46.6 | element 6 |
| 11 | 62.883 | 0.2 | air |  |
| 12 | 19.599 | 2 | 1.94595 / 18 | element 7 |
| 13 | 111.879 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 12.943 | 3.29 | 1.55332 / 71.7 | element 8, asphere |
| 16 | -54545.449 | 0.2 | air | asphere |
| 17 | 13.671 | 2.52 | 1.43875 / 94.9 | element 9 |
| 18 | -123.226 | 0.32 | air |  |
| 19 | 17.759 | 0.6 | 1.834 / 37.2 | element 10 |
| 20 | 9.367 | d20 | air |  |
| 21 | 21.415 | 0.7 | 1.90366 / 31.3 | element 11 |
| 22 | 8.94 | 2.68 | 1.59276 / 40.1 | element 12 |
| 23 | 60.355 | d23 | air |  |
| 24 | 21.419 | 2.14 | 1.49796 / 81.5 | element 13 |
| 25 | -51.928 | 0.6 | 2.00069 / 25.5 | element 14 |
| 26 | -99.982 | d26 | air |  |
| 27 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.47 | air |  |
| 29 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -2.4158 | 7.89141E-05 | -3.47105E-07 | 6.16247E-09 | -4.91024E-11 |
| 16 | -18956000000 | 2.26087E-05 | 1.86093E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.86 | mm | 0.0154 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.52 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.55 | mm | 0.0422 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 78.7 | mm | 0.315 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.52 | mm | 0.0394 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 215 | mm | 0.86 | printed | TABLE-US-00005 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.52 | mm | 0.107 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_2`
  (calculated 0.53297). The patent means something else, or the number was misread.
