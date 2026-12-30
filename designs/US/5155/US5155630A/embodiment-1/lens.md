# Video lens, 8 elements, 10.27 to 29.6 mm, f/1.73 to 1.64

- lens: US5155630A/embodiment-1
- source: US5155630A
- example: Table 1, Embodiment 1 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.27 to 29.6
- f_number: 1.73 to 1.64
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 10.27 to 29.6 mm at f/1.73 to 1.64. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d16 |
|---|---|---|---|---|---|
| 1 | 29.6 | 1.73 | 16.386 | 3.2 | 8.316606 |
| 2 | 15 | 1.64 | 8.947 | 15.31 | 8.316183 |
| 3 | 10.27 | 1.64 | 2 | 19.233 | 8.316205 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.87 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | 17.513 | 1.3 | air |  |
| 3 | 19.302 | 5 | 1.713 / 53.93 | element 2 |
| 4 | -198.263 | d4 | air |  |
| 5 | -47.619 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 8.403 | 1.9 | air | asphere |
| 7 | 11.995 | 2.8 | 1.84666 / 23.83 | element 4 |
| 8 | 21.251 | d8 | air |  |
| 9 | infinity | 2.2 | air | stop |
| 10 | -36.115 | 3.4 | 1.7725 / 49.77 | element 5, asphere |
| 11 | -15.833 | 4.6 | air |  |
| 12 | 213.858 | 2.8 | 1.84666 / 23.83 | element 6 |
| 13 | 16.582 | 4.8 | 1.713 / 53.93 | element 7 |
| 14 | -15.312 | 5 | air |  |
| 15 | infinity | 8.6 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -1.2133E-04 | -6.6114E-07 | -3.108E-08 |
| 10 | 0 | -1.277E-04 | -8.8962E-10 | -1.6502E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.6 | mm | 0.118 | printed | Table 1, Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | Table 1, Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 10.27 | mm | 0.0411 | printed | Table 1, Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon; K = epsilon - 1 (epsilon 0.1 x 10 = 1 is a sphere with added terms).
- The flat surface 9 is taken as the stop; it moves with no lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
