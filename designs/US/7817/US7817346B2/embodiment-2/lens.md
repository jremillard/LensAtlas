# Zoom lens, 21 elements, 24.7 to 68.28 mm, f/2.89 to 2.91

- lens: US7817346B2/embodiment-2
- source: US7817346B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 68.28
- f_number: 2.89 to 2.91
- half_field_deg: 41.95 to 17.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capture apparatus". It has 21
elements and 2 aspheric surfaces. The focal length is 24.7 to 68.28 mm at f/2.89 to 2.91, with a
half field of 41.95 to 17.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 2.89 | 41.95 | 2.869 | 15.651 | 8.317 | 36.815937 |
| 2 | 37.98 | 2.89 | 29.6 | 10.842 | 7.28 | 3.117 | 50.004148 |
| 3 | 68.28 | 2.91 | 17.25 | 28.691 | 1 | 0.5 | 65.177837 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 499.87 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 72.433 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 72.433 | 7.549 | 1.83481 / 42.72 | element 3 |
| 4 | 543.957 | 0.15 | air |  |
| 5 | 51.875 | 6.422 | 1.83481 / 42.72 | element 4 |
| 6 | 120.44 | d6 | air |  |
| 7 | 101.813 | 1.3 | 1.7725 / 49.36 | element 5, asphere |
| 8 | 16.363 | 9.742 | air |  |
| 9 | -28.617 | 1 | 1.755 / 52.32 | element 6 |
| 10 | 75.219 | 0.259 | air |  |
| 11 | 50.587 | 7.819 | 1.80518 / 25.46 | element 7 |
| 12 | -40.687 | 2.355 | air |  |
| 13 | -20.462 | 1 | 1.7725 / 49.62 | element 8 |
| 14 | -36.019 | d14 | air |  |
| 15 | infinity | 1.7 | air | stop |
| 16 | 41.01 | 1 | 1.883 / 40.8 | element 9 |
| 17 | 23.512 | 0.01 | 1.514 / 42.83 | element 10 |
| 18 | 23.512 | 8.316 | 1.65844 / 50.85 | element 11 |
| 19 | -90.909 | 0.15 | air |  |
| 20 | 116.447 | 3.429 | 1.83481 / 42.72 | element 12 |
| 21 | -130.962 | 1.86 | air |  |
| 22 | -47.713 | 1.2 | 1.90366 / 31.32 | element 13 |
| 23 | -328.584 | d23 | air |  |
| 24 | 36.187 | 7.84 | 1.497 / 81.61 | element 14 |
| 25 | -50.232 | 0.15 | air |  |
| 26 | 56.411 | 3.716 | 1.497 / 81.61 | element 15 |
| 27 | -217.711 | 1.286 | air |  |
| 28 | -130.474 | 0.95 | 1.90366 / 31.32 | element 16 |
| 29 | 59.677 | 0.01 | 1.514 / 42.83 | element 17 |
| 30 | 59.677 | 8.271 | 1.48749 / 70.44 | element 18 |
| 31 | -23.811 | 0.01 | 1.514 / 42.83 | element 19 |
| 32 | -23.811 | 1.45 | 1.7725 / 49.36 | element 20 |
| 33 | 236.729 | 4.472 | air | asphere |
| 34 | -69.191 | 3.884 | 1.834 / 37.34 | element 21 |
| 35 | -33.324 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 1.2935357E-05 | -2.4245077E-08 | 1.3473347E-10 | -4.0439169E-13 | 6.4586668E-16 |
| 33 | 0 | 1.7256069E-05 | -2.5915582E-09 | 1.0983191E-11 | -3.8855952E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 37.98 | mm | 0.152 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 68.28 | mm | 0.273 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
