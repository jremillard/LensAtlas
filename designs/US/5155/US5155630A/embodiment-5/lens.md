# Video lens, 8 elements, 9.28 to 52.5 mm, f/1.88 to 1.43

- lens: US5155630A/embodiment-5
- source: US5155630A
- example: Table 5, Embodiment 5 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.28 to 52.5
- f_number: 1.88 to 1.43
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 9.28 to 52.5 mm at f/1.88 to 1.43. The table gives 3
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
| 1 | 52.5 | 1.88 | 33.978 | 3 | 9.2 | 7 | 6.853242 |
| 2 | 19 | 1.64 | 17.464 | 19.514 | 6.58 | 9.62 | 6.853693 |
| 3 | 9.28 | 1.43 | 1.999 | 34.979 | 8.2 | 8 | 6.85406 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.667 | 1.8 | 1.84666 / 23.83 | element 1 |
| 2 | 23.981 | 1.3 | air |  |
| 3 | 25.401 | 6 | 1.7725 / 49.77 | element 2 |
| 4 | -1191.696 | d4 | air |  |
| 5 | -54.168 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 9.816 | 2.4 | air | asphere |
| 7 | 15.942 | 3.3 | 1.84666 / 23.83 | element 4 |
| 8 | 34.513 | d8 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 52.632 | 3.3 | 1.7725 / 49.77 | element 5 |
| 11 | -63.458 | d11 | air | asphere |
| 12 | 46.159 | 1.7 | 1.84666 / 23.83 | element 6 |
| 13 | 13.526 | 5.5 | 1.713 / 53.93 | element 7 |
| 14 | -24.477 | d14 | air |  |
| 15 | infinity | 6 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.0573E-04 | 3.9421E-08 | -1.625E-08 | 5.8215E-12 | -1.2366E-13 |
| 11 | 0 | 4.067E-05 | -7.2951E-07 | 1.855E-08 | -2.1079E-10 | 9.3874E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Table 5, Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Table 5, Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 9.28 | mm | 0.0371 | printed | Table 5, Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon; K = epsilon - 1 (epsilon 0.1 x 10 = 1 is a sphere with added terms).
- The flat surface 9 is taken as the stop; it moves with no lens.
- A_12 of surface 11 = -0.93874 x 10^-12 is printed; +0.93874 x 10^-12 is used: with the printed
  value the light misses the focus by millimetres at full aperture, with the changed one all three
  zoom positions are sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
