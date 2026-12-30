# Video lens, 8 elements, 9.28 to 52.5 mm, f/1.83 to 1.43

- lens: US5155630A/embodiment-8
- source: US5155630A
- example: Table 8, Embodiment 8 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.28 to 52.5
- f_number: 1.83 to 1.43
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 9.28 to 52.5 mm at f/1.83 to 1.43. The table gives 3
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

| position | focal length | F-number | d4 | d8 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 1.83 | 35.411 | 2.7 | 10.1 | 7 | 9.655261 |
| 2 | 19 | 1.64 | 18.273 | 19.838 | 8.653 | 8.447 | 9.654021 |
| 3 | 9.28 | 1.43 | 1.999 | 36.112 | 10.598 | 6.502 | 9.654059 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.2 | 1.8 | 1.84666 / 23.82 | element 1 |
| 2 | 23.58 | 1.3 | air |  |
| 3 | 24.835 | 6 | 1.7725 / 49.77 | element 2 |
| 4 | 439.725 | d4 | air |  |
| 5 | -53.816 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 9.8 | 3.2 | air | asphere |
| 7 | 17.999 | 2.7 | 1.84666 / 23.82 | element 4 |
| 8 | 42.31 | d8 | air |  |
| 9 | infinity | 1.8 | air | stop |
| 10 | 82.133 | 3.1 | 1.67 / 57.07 | element 5 |
| 11 | -40.814 | d11 | air | asphere |
| 12 | 44.629 | 1.4 | 1.84666 / 23.82 | element 6 |
| 13 | 14.915 | 5.2 | 1.691 / 54.75 | element 7 |
| 14 | -24.568 | d14 | air |  |
| 15 | infinity | 6 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -2.423 | 2.0643E-04 | -6.8665E-07 | -3.7424E-10 |
| 11 | -3.7509 | 1.821E-05 | 1.3638E-07 | -4.3128E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Table 8, Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Table 8, Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 9.28 | mm | 0.0371 | printed | Table 8, Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon; K = epsilon - 1 (epsilon 0.1 x 10 = 1 is a sphere with added terms).
- The flat surface 9 is taken as the stop; it moves with no lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
