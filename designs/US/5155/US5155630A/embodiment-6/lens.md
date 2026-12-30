# Video lens, 8 elements, 9.28 to 52.5 mm, f/1.86 to 1.43

- lens: US5155630A/embodiment-6
- source: US5155630A
- example: Table 6, Embodiment 6 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.28 to 52.5
- f_number: 1.86 to 1.43
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 9.28 to 52.5 mm at f/1.86 to 1.43. The table gives 3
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
| 1 | 52.5 | 1.86 | 33.856 | 3 | 10.3 | 7 | 6.338971 |
| 2 | 19 | 1.64 | 17.439 | 19.417 | 7.703 | 9.597 | 6.340093 |
| 3 | 9.28 | 1.43 | 2 | 34.856 | 9.273 | 8.027 | 6.340668 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.516 | 1.8 | 1.84666 / 23.83 | element 1 |
| 2 | 23.602 | 1.3 | air |  |
| 3 | 24.894 | 6.2 | 1.7725 / 49.77 | element 2 |
| 4 | 5632.847 | d4 | air |  |
| 5 | -41.757 | 1 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 11.17 | 2.3 | air |  |
| 7 | 15.567 | 3.2 | 1.84666 / 23.83 | element 4 |
| 8 | 28.405 | d8 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 77.449 | 3 | 1.7725 / 49.77 | element 5 |
| 11 | -46.134 | d11 | air | asphere |
| 12 | 44.364 | 1.7 | 1.84666 / 23.83 | element 6 |
| 13 | 13.732 | 5.5 | 1.713 / 53.93 | element 7 |
| 14 | -24.092 | d14 | air |  |
| 15 | infinity | 6 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 6.3391E-05 | -5.7723E-07 | 1.3923E-08 | -2.0292E-10 | 1.1097E-12 |
| 11 | 0 | 4.3682E-05 | -9.3706E-07 | 2.2915E-08 | -2.1944E-10 | 7.1231E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Table 6, Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Table 6, Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 9.28 | mm | 0.0371 | printed | Table 6, Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon; K = epsilon - 1 (epsilon 0.1 x 10 = 1 is a sphere with added terms).
- The flat surface 9 is taken as the stop; it moves with no lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
