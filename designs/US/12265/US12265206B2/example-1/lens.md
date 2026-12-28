# Zoom lens, 10 elements, 4.92 to 24.12 mm, f/2.1 to 5.3

- lens: US12265206B2/example-1
- source: US12265206B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.92 to 24.12
- f_number: 2.1 to 5.3
- half_field_deg: 42.5 to 7.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
10 elements and 3 aspheric surfaces. The focal length is 4.92 to 24.12 mm at f/2.1 to 5.3, with a
half field of 42.5 to 7.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 4.92 | 2.1 | 42.5 | 15.65 | 0.4 |
| 2 | 14.52 | 3.7 | 12.6 | 2.94 | 8.05 |
| 3 | 24.12 | 5.3 | 7.57 | 0.35 | 15.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -122.971 | 1.28 | 2.0509 / 26.9 | element 1 |
| 2 | -28.596 | 0.6 | 1.88202 / 37.2 | element 2 |
| 3 | 11.584 | 2.34 | air | asphere |
| 4 | -35.401 | 0.45 | 1.497 / 81.5 | element 3 |
| 5 | 8.913 | 1.95 | 2.0509 / 26.9 | element 4 |
| 6 | 22.143 | d6 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 10.057 | 1.7 | 1.6935 / 53.2 | element 5, asphere |
| 9 | 18.337 | 0.15 | air | asphere |
| 10 | 7.324 | 3.59 | 1.497 / 81.5 | element 6 |
| 11 | -6.912 | 0.16 | air |  |
| 12 | -25.494 | 0.45 | 1.92286 / 18.9 | element 7 |
| 13 | 32.635 | 1.64 | air |  |
| 14 | 13.158 | 2.74 | 1.85478 / 24.8 | element 8 |
| 15 | -401.405 | 0.97 | air |  |
| 16 | -4.552 | 0.45 | 1.90366 / 31.3 | element 9 |
| 17 | -13.043 | d17 | air |  |
| 18 | 32.993 | 1.08 | 1.95906 / 17.5 | element 10 |
| 19 | -118.561 | 0.9 | air |  |
| 20 | infinity | 0.5 | 1.52 / 61.4 |  |
| 21 | infinity | 2.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.41581E-04 | 3.63957E-07 | 5.61312E-08 | -1.34655E-10 |
| 8 | 0 | -4.57301E-04 | -2.56965E-05 | -1.44572E-06 | 1.59999E-08 |
| 9 | 0 | 7.93148E-05 | 1.13199E-06 | -2.68201E-06 | 1.77107E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.92 | mm | 0.0197 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.12 | mm | 0.00848 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.5 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 14.52 | mm | 0.0581 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.12 | mm | 0.00848 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 24.12 | mm | 0.0965 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.12 | mm | 0.0121 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 2.09426): the printed (rounded) data put the paraxial focus
  at 2.09 at the tele end; printed BF is the last space, 2.12.
