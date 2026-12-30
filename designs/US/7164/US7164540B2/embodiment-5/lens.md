# Zoom lens, 9 elements, 28.50 to 138.00 mm, f/5.3 to 12

- lens: US7164540B2/embodiment-5
- source: US7164540B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.50 to 138.00
- f_number: 5.3 to 12
- half_field_deg: 36.6 to 8.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and 4
aspheric surfaces. The focal length is 28.50 to 138.00 mm at f/5.3 to 12, with a half field of 36.6
to 8.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 28.50 | 5.3 | 36.6 | 1.8 | 3.3 | 11.75 | 8.288348 |
| 2 | 70.00 | 7.7 | 17.1 | 9.99 | 3 | 3.44 | 39.698884 |
| 3 | 138.00 | 12 | 8.7 | 15.8 | 0.3 | 3.48 | 65.758844 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.696 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | -56.953 | 0.1 | air |  |
| 3 | 36.288 | 2.9 | 1.58913 / 61.2 | element 2 |
| 4 | -57.074 | d4 | air |  |
| 5 | -16.922 | 1 | 1.804 / 46.6 | element 3, asphere |
| 6 | 10.343 | 2.98 | 1.78472 / 25.7 | element 4 |
| 7 | 40.454 | d7 | air |  |
| 8 | 10.875 | 1 | 1.84666 / 23.8 | element 5 |
| 9 | 7.647 | 3.7 | 1.58913 / 61.2 | element 6 |
| 10 | -101.328 | 0.2 | air | asphere |
| 11 | 51.984 | 2.36 | 1.51633 / 64.1 | element 7 |
| 12 | -21.403 | d12 | air |  |
| 13 | -96.239 | 2.71 | 1.60585 / 27 | element 8, asphere |
| 14 | -22.327 | 3.22 | air | asphere |
| 15 | -9.69 | 1.3 | 1.72916 / 54.7 | element 9 |
| 16 | 8650.45 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 3.3464e-05 | 4.2469e-07 | -5.041e-09 |
| 10 | 0 | 0.00015477 | 9.8126e-07 | -1.0973e-08 |
| 13 | 0 | 6.2569e-05 | 9.761e-07 | 8.106e-09 |
| 14 | 0 | -1.9172e-05 | 1.2386e-06 | 6.0275e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.50 | mm | 0.114 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 70.00 | mm | 0.28 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 138.00 | mm | 0.552 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.3 | mm | 0.0332 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.74 | mm | 0.159 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.85 | mm | 0.263 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Element 7: the patent prints the index 1.60858 for an Abbe number of 27.0. With 1.60585 all
  printed focal lengths and back focal distances follow; other patents of the maker use this glass,
  1.60585 / 27.0.
