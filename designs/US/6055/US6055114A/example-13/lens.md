# Zoom lens, 16 elements, 28.8 to 194 mm, f/2.88

- lens: US6055114A/example-13
- source: US6055114A
- example: Example 13, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 2.88
- half_field_deg: 38.12 to 6.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194 mm at f/2.88, with a half field of 38.12 to
6.16 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.88 | 38.115 | 1.4667 | 8.3049 | 46.0314 | 39.5925 | 3.8441 | 38.002246 |
| 2 | 70 | 2.88 | 16.685 | 26.7287 | 8.3049 | 21.9738 | 11.1567 | 12.4549 | 57.827945 |
| 3 | 140 | 2.88 | 8.51 | 47.6556 | 11.1757 | 8.9055 | 3.4583 | 6.77 | 71.212026 |
| 4 | 194 | 2.88 | 6.155 | 55.0299 | 13.9284 | 1.75 | 1.6 | 3.6349 | 76.205709 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 198.2709 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | 89.8483 | 1 | air |  |
| 3 | 88.6175 | 10.8 | 1.603 / 65.42 | element 2 |
| 4 | -340.0238 | 0.1 | air |  |
| 5 | 73.7095 | 5.2 | 1.713 / 53.93 | element 3 |
| 6 | 153.6693 | d6 | air |  |
| 7 | 277.6968 | 1.2 | 1.79668 / 45.37 | element 4, asphere |
| 8 | 34.1275 | 7.4 | air |  |
| 9 | -162.7658 | 0.9 | 1.7725 / 49.61 | element 5 |
| 10 | 38.8612 | 5.3 | 1.84666 / 23.83 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | -46.0766 | 1 | 1.6516 / 58.44 | element 7 |
| 13 | 90.6302 | 2.8 | 1.84666 / 23.83 | element 8 |
| 14 | 1186.52 | d14 | air |  |
| 15 | infinity | 0.72 | air | stop |
| 16 | -321.4315 | 2.25 | 1.59318 / 67.87 | element 9 |
| 17 | -98.7415 | 0.1 | air |  |
| 18 | 61.1386 | 9.2 | 1.59318 / 67.87 | element 10 |
| 19 | -42.5094 | 1 | 1.834 / 37.35 | element 11 |
| 20 | -296.1661 | d20 | air |  |
| 21 | 85.1944 | 12.15 | 1.713 / 53.93 | element 12, asphere |
| 22 | -112.0244 | 2.6 | air |  |
| 23 | 66.9878 | 12 | 1.49782 / 82.52 | element 13 |
| 24 | -47.2487 | 0.1 | air |  |
| 25 | -116.3858 | 6.3 | 1.834 / 37.35 | element 14 |
| 26 | 34.2324 | d26 | air |  |
| 27 | 125.4407 | 4.95 | 1.70154 / 41.15 | element 15 |
| 28 | -72.224 | 3.1 | air |  |
| 29 | -43.6389 | 1 | 1.835 / 42.97 | element 16 |
| 30 | -64.4054 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -8.8623 | 4.611E-07 | -4.1866E-10 | 1.2514E-12 | -9.731E-16 |
| 21 | 1.877 | -3.2424E-06 | -1.7925E-09 | 1.0193E-12 | -4.6187E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 13 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38 | mm | 0.152 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 13 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.8242 | mm | 0.231 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | lens table of Example 13 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.207 | mm | 0.285 | printed | lens table of Example 13 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | lens table of Example 13 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 76.2 | mm | 0.305 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- In the table of aspheres the patent prints "r" in place of the conical coefficient kappa; the
  value is taken as kappa = 1 + K.
