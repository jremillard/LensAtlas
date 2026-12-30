# Zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.88

- lens: US8446680B2/embodiment-2
- source: US8446680B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 2.88
- half_field_deg: 42.15 to 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 18
elements and 2 aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/2.88, with a half field
of 42.15 to 16.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.88 | 42.15 | 2.25 | 13.59 | 7.37 | 37.347428 |
| 2 | 28.28 | 2.88 | 27.1 | 13.39 | 5.88 | 3.04 | 49.322457 |
| 3 | 48.5 | 2.88 | 16.5 | 24.98 | 1 | 1 | 62.404921 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 248.293 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 77.442 | 6.35 | 1.7725 / 49.62 | element 2 |
| 3 | 828.406 | 0.15 | air |  |
| 4 | 45.449 | 5.21 | 1.7725 / 49.62 | element 3 |
| 5 | 110.351 | d5 | air |  |
| 6 | 113.927 | 0.2 | 1.5342 / 41.73 | element 4, asphere |
| 7 | 56.745 | 0.9 | 1.883 / 40.8 | element 5 |
| 8 | 14.097 | 7.45 | air |  |
| 9 | -69.99 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 40.222 | 0.3 | air |  |
| 11 | 32.926 | 4.5 | 1.68893 / 31.16 | element 7 |
| 12 | -45.389 | 2.2 | air |  |
| 13 | -17.971 | 0.9 | 1.6968 / 55.46 | element 8 |
| 14 | 45.827 | 2.91 | 1.84666 / 23.78 | element 9 |
| 15 | -80.002 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 46.571 | 4.71 | 1.67003 / 47.2 | element 10 |
| 18 | -39.402 | 0.2 | air |  |
| 19 | 30.784 | 3.77 | 1.497 / 81.61 | element 11 |
| 20 | 428.374 | 2.65 | air |  |
| 21 | -34.23 | 1 | 1.883 / 40.8 | element 12 |
| 22 | 100 | d22 | air |  |
| 23 | 32.526 | 6.3 | 1.497 / 81.61 | element 13 |
| 24 | -37.54 | 1.03 | air |  |
| 25 | -840.729 | 2 | 1.84666 / 23.78 | element 14 |
| 26 | 80 | 0.3 | 1.5342 / 41.73 | element 15 |
| 27 | 368.156 | 2.14 | air | asphere |
| 28 | -61.84 | 0.9 | 1.90366 / 31.31 | element 16 |
| 29 | 43.876 | 5.79 | 1.48749 / 70.44 | element 17 |
| 30 | -42.016 | 1 | air |  |
| 31 | 220.022 | 4.1 | 1.744 / 44.72 | element 18 |
| 32 | -35.281 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -1 | 2.35434E-05 | -3.61352E-08 | 3.41749E-11 | 1.60056E-13 | -8.80277E-17 |
| 27 | -1 | 3.09658E-05 | 9.09172E-09 | 2.01951E-12 | 1.2571E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.34 | mm | 0.149 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 28.28 | mm | 0.113 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.31 | mm | 0.197 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.35 | mm | 0.249 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The term A12 is printed once, in the first of two columns. So it belongs to surface 6, as in
  embodiment 1.
