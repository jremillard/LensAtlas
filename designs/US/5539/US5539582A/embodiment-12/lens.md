# Zoom lens, 7 elements, 36 to 101.8 mm, f/4.1 to 8.2

- lens: US5539582A/embodiment-12
- source: US5539582A
- example: Embodiment 12 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.8
- f_number: 4.1 to 8.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 36 to 101.8 mm at f/4.1 to 8.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d5 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 11.64 | 6 | 12.089 | 13.39149 |
| 2 | 60.6 | 6.1 | 5.64 | 6 | 5.428 | 36.57899 |
| 3 | 101.8 | 8.2 | 2.3 | 0.6 | 3.1 | 65.16972 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.694 | 1.1 | 1.7545 / 51.57 | element 1 |
| 2 | 15.654 | 1.85 | air |  |
| 3 | 17.077 | 4.3 | 1.65446 / 33.86 | element 2 |
| 4 | 45.548 | d4 | air |  |
| 5 | infinity | d5 | air |  |
| 6 | 14.466 | 4.55 | 1.60311 / 60.74 | element 3, asphere |
| 7 | -1999.999 | 0.9 | air | asphere |
| 8 | -153.34 | 4.1 | 1.84666 / 23.82 | element 4 |
| 9 | 15.537 | 0.5 | air |  |
| 10 | 22.287 | 3.633 | 1.6398 / 34.55 | element 5 |
| 11 | -21.71 | 1.7 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -68.951 | 3.75 | 1.5834 / 30.23 | element 6, asphere |
| 14 | -17.745 | 2.45 | air |  |
| 15 | -11.434 | 1 | 1.7545 / 51.57 | element 7 |
| 16 | -109.908 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.6669E-05 | -1.9501E-07 | -5.6894E-09 | 5.9627E-11 | -8.0346E-13 |
| 7 | 0 | 1.0333E-05 | -2.9132E-07 | -3.4902E-09 | 1.5752E-11 | -3.4427E-13 |
| 13 | 0 | 4.6345E-05 | -1.769E-07 | 1.5198E-08 | -2.0822E-10 | 1.1789E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 101.8 | mm | 0.407 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term A8 of surface 6 is -0.56894E-8, the patent text has -0.56894E-11.
  With it the light from the axis meets in one point at all three positions; embodiment 11, nearly
  the same lens, has terms of this size.
- The table was read by an AI from the text of the patent and traced before it was taken.
