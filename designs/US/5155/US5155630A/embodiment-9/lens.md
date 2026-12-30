# Video lens, 8 elements, 9.28 to 52.5 mm, f/1.9 to 1.43

- lens: US5155630A/embodiment-9
- source: US5155630A
- example: Table 9, Embodiment 9 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.28 to 52.5
- f_number: 1.9 to 1.43
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 9.28 to 52.5 mm at f/1.9 to 1.43. The table gives 3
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
| 1 | 52.5 | 1.9 | 34.665 | 3 | 11.4 | 7 | 7.076441 |
| 2 | 19 | 1.64 | 18.01 | 19.656 | 9.033 | 9.367 | 7.074359 |
| 3 | 9.28 | 1.43 | 2 | 35.665 | 10.713 | 7.687 | 7.073799 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.683 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 23.474 | 1.4 | air |  |
| 3 | 24.829 | 6 | 1.7725 / 49.77 | element 2 |
| 4 | 921.795 | d4 | air |  |
| 5 | -83.333 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 10.363 | 3 | air |  |
| 7 | 25.391 | 3.5 | 1.84666 / 23.83 | element 4, asphere |
| 8 | 68.915 | d8 | air |  |
| 9 | infinity | 2.1 | air | stop |
| 10 | 148.259 | 3 | 1.7725 / 49.77 | element 5, asphere |
| 11 | -35.983 | d11 | air |  |
| 12 | 48.401 | 1.7 | 1.84666 / 23.83 | element 6 |
| 13 | 14.523 | 5.5 | 1.713 / 53.93 | element 7 |
| 14 | -25.096 | d14 | air |  |
| 15 | infinity | 6 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 5.986E-05 | -6.5476E-08 | 3.4805E-08 | -9.966E-10 | 9.5496E-12 |
| 10 | 0 | -1.056E-05 | -1.0734E-06 | 3.1135E-08 | -4.3306E-10 | 2.214E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Table 9, Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Table 9, Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 9.28 | mm | 0.0371 | printed | Table 9, Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon; K = epsilon - 1 (epsilon 0.1 x 10 = 1 is a sphere with added terms).
- The flat surface 9 is taken as the stop; it moves with no lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
