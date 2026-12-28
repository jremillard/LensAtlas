# Projection lens, 14 elements, 20 to 24 mm, f/4.03 to 4.39

- lens: US7995283B2/embodiment-3
- source: US7995283B2
- example: Embodiment 3 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20 to 24
- f_number: 4.03 to 4.39
- half_field_deg: 47.3 to 42
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus
including zoom lens". It has 14 elements and 2 aspheric surfaces. The focal length is 20 to 24 mm at
f/4.03 to 4.39, with a half field of 47.3 to 42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 20 | 4.03 | 47.3 | 9.9 | 7.17 | 1.82 | 52.82 |
| 2 | 22 | 4.21 | 44.5 | 7.01 | 6.12 | 2.18 | 56.39 |
| 3 | 24 | 4.39 | 42 | 4.86 | 4.66 | 2.62 | 59.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.323 | 3.2 | 1.94087 / 17.4 | element 1 |
| 2 | 30.415 | 7.48 | air |  |
| 3 | 55.054 | 3.5 | 1.58313 / 59.4 | element 2 |
| 4 | 17.571 | 8.79 | air | asphere |
| 5 | 72.184 | 5.78 | 1.69895 / 30.1 | element 3 |
| 6 | -138.453 | 1.8 | 1.497 / 81.5 | element 4 |
| 7 | 19.237 | d7 | air |  |
| 8 | 133.204 | 2.86 | 1.78472 / 25.7 | element 5 |
| 9 | -66.568 | 1.64 | air |  |
| 10 | -30.338 | 1.2 | 1.60311 / 60.6 | element 6 |
| 11 | 40.136 | 0.2 | air |  |
| 12 | 24.159 | 4.37 | 1.56732 / 42.8 | element 7 |
| 13 | -44.037 | 9.14 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -16.186 | 1 | 1.83481 / 42.7 | element 8 |
| 16 | -24.701 | 0.2 | air |  |
| 17 | 21.486 | 3.42 | 1.5927 / 35.3 | element 9 |
| 18 | -80.316 | 0.2 | air |  |
| 19 | 89.52 | 1 | 1.834 / 37.2 | element 10 |
| 20 | 14.391 | 8.01 | 1.497 / 81.5 | element 11 |
| 21 | -20.31 | d21 | air |  |
| 22 | -16.472 | 1.2 | 1.834 / 37.2 | element 12 |
| 23 | -188.001 | 0.15 | air |  |
| 24 | 99.654 | 8.11 | 1.497 / 81.5 | element 13 |
| 25 | -23.654 | 0.15 | air |  |
| 26 | -143.782 | 5 | 1.58313 / 59.4 | element 14 |
| 27 | -36.236 | d27 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.597928 | -9.56083E-06 | -5.27977E-09 | -5.43339E-12 | -2.31023E-14 |
| 27 | 0 | 1.2983E-05 | 9.9841E-09 | 2.65587E-11 | -3.51774E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | the lens table of Embodiment 3 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 52.82 | mm | 0.211 | printed | the lens table of Embodiment 3 |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | the lens table of Embodiment 3 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.39 | mm | 0.226 | printed | the lens table of Embodiment 3 |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | the lens table of Embodiment 3 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.56 | mm | 0.238 | printed | the lens table of Embodiment 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07995283-3.ZMX` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
