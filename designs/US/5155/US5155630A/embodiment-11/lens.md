# Video lens, 8 elements, 9.25 to 52.5 mm, f/1.91 to 1.43

- lens: US5155630A/embodiment-11
- source: US5155630A
- example: Table 11, Embodiment 11 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.25 to 52.5
- f_number: 1.91 to 1.43
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 9.25 to 52.5 mm at f/1.91 to 1.43. The table gives 3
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
| 1 | 52.5 | 1.91 | 34.494 | 2.4 | 11.7 | 7 | 7.150269 |
| 2 | 19 | 1.64 | 17.801 | 19.092 | 9.738 | 8.962 | 7.153058 |
| 3 | 9.25 | 1.43 | 2 | 34.894 | 11.543 | 7.157 | 7.153329 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.743 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 23.197 | 1.4 | air |  |
| 3 | 24.527 | 5.8 | 1.7725 / 49.77 | element 2 |
| 4 | 575.688 | d4 | air |  |
| 5 | -123.03 | 1.1 | 1.7725 / 49.77 | element 3 |
| 6 | 9.653 | 2.7 | air |  |
| 7 | 26.736 | 3.1 | 1.84666 / 23.83 | element 4 |
| 8 | 88.694 | d8 | air | asphere |
| 9 | infinity | 1.9 | air | stop |
| 10 | 82.697 | 2.8 | 1.7725 / 49.77 | element 5, asphere |
| 11 | -47.329 | d11 | air |  |
| 12 | 30.916 | 1.5 | 1.84666 / 23.83 | element 6 |
| 13 | 12.226 | 5.4 | 1.713 / 53.93 | element 7 |
| 14 | -32.499 | d14 | air |  |
| 15 | infinity | 6 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.0254E-04 | 2.4243E-06 | -1.423E-07 | 3.1347E-09 | -2.6838E-11 |
| 10 | 0 | -2.6565E-05 | 4.6836E-07 | -9.938E-09 | 8.184E-11 | -2.0819E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Table 11, Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Table 11, Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.037 | printed | Table 11, Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints epsilon; K = epsilon - 1 (epsilon 0.1 x 10 = 1 is a sphere with added terms).
- The flat surface 9 is taken as the stop; it moves with no lens.
- A_4 of surface 10 = +0.26565 x 10^-4 is printed; -0.26565 x 10^-4 is used: with the printed value
  the light misses the focus by millimetres at full aperture, with the changed one all three zoom
  positions are sharp.
- The table prints the shortest focal length as 9.25; table 12 gives 9.28 for this embodiment.
- The table was read by an AI from the text of the patent and traced before it was taken.
