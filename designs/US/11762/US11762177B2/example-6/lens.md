# Zoom lens, 18 elements, 6.49 to 94.07 mm, f/1.65 to 4.93

- lens: US11762177B2/example-6
- source: US11762177B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 94.07
- f_number: 1.65 to 4.93
- half_field_deg: 26.26 to 1.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 2 aspheric surfaces. The focal length is 6.49 to 94.07 mm at
f/1.65 to 4.93, with a half field of 26.26 to 1.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d27 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | 1.65 | 26.26 | 1 | 41.79 | 11.99 | 2.52 | 2.12 | 5.05323 |
| 2 | 45.06 | 3 | 4.06 | 33.64 | 9.16 | 4.16 | 3.41 | 9.06 | 5.03135 |
| 3 | 94.07 | 4.93 | 1.95 | 40.8 | 1.99 | 1.4 | 2.59 | 12.64 | 5.040967 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 265.987 | 1.6 | 1.83481 / 42.7 | element 1 |
| 2 | 49.247 | 4.85 | 1.497 / 81.5 | element 2 |
| 3 | -282.143 | 0.15 | air |  |
| 4 | 49.911 | 3.92 | 1.497 / 81.5 | element 3 |
| 5 | 4720.766 | 0.1 | air |  |
| 6 | 38.999 | 3.05 | 1.497 / 81.5 | element 4 |
| 7 | 84.947 | d7 | air |  |
| 8 | 21.337 | 0.8 | 1.83481 / 42.7 | element 5 |
| 9 | 12.985 | 2.91 | air |  |
| 10 | 98.809 | 0.6 | 1.804 / 46.5 | element 6 |
| 11 | 15.404 | 3.02 | air |  |
| 12 | -30.355 | 0.6 | 1.7725 / 49.6 | element 7 |
| 13 | 5366.957 | 6.75 | air |  |
| 14 | 56.802 | 2.23 | 1.95906 / 17.5 | element 8 |
| 15 | -1016.384 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 13.506 | 4.21 | 1.497 / 81.5 | element 9 |
| 18 | 86.78 | 2.13 | air |  |
| 19 | 12.817 | 4.66 | 1.497 / 81.5 | element 10, asphere |
| 20 | -33.522 | 0.5 | air | asphere |
| 21 | -33.493 | 0.7 | 1.83481 / 42.7 | element 11 |
| 22 | 16.492 | 0.54 | air |  |
| 23 | 29.446 | 0.6 | 1.804 / 46.5 | element 12 |
| 24 | 19.989 | 3.52 | 1.497 / 81.5 | element 13 |
| 25 | -15.476 | 0.14 | air |  |
| 26 | 15.761 | 2.27 | 1.497 / 81.5 | element 14 |
| 27 | -110.714 | d27 | air |  |
| 28 | -58.757 | 1.11 | 1.95906 / 17.5 | element 15 |
| 29 | -18.156 | 0.4 | 1.90525 / 35 | element 16 |
| 30 | 6.916 | d30 | air |  |
| 31 | 17.619 | 0.6 | 1.84666 / 23.8 | element 17 |
| 32 | 9.545 | 3.37 | 1.71999 / 50.2 | element 18 |
| 33 | -15.246 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -1.2019 | 2.45902E-05 | 1.4483E-07 | -4.63444E-10 |
| 20 | 0 | 1.56539E-04 | -3.06033E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 45.06 | mm | 0.18 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.07 | mm | 0.0225 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 94.07 | mm | 0.376 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.07 | mm | 0.047 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 5.03135). The
  patent means something else, or the number was misread.
