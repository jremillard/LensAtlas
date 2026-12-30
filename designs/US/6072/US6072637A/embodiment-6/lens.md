# Zoom lens, 8 elements, 39.1 to 87.3 mm, f/4.12 to 7

- lens: US6072637A/embodiment-6
- source: US6072637A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.1 to 87.3
- f_number: 4.12 to 7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 6
aspheric surfaces. The focal length is 39.1 to 87.3 mm at f/4.12 to 7. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.12 | 1.5 | 8.5 | 23.869 | 7.739697 |
| 2 | 87.3 | 7 | 17.5 | 6.065 | 10.875 | 38.16983 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.822 | 2 | 1.84666 / 23.82 | element 1 |
| 2 | 24.038 | 0.5 | air | asphere |
| 3 | 27.548 | 5 | 1.5168 / 64.2 | element 2 |
| 4 | 714.291 | d4 | air |  |
| 5 | -53.899 | 1.6 | 1.807 / 39.79 | element 3, asphere |
| 6 | 13.245 | 0.5 | air |  |
| 7 | 13.812 | 4.6 | 1.78472 / 25.75 | element 4 |
| 8 | 111.088 | d8 | air | asphere |
| 9 | infinity | 11 | 1.5168 / 64.2 | plate |
| 10 | infinity | 0.2 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 22.991 | 1.735 | 1.84666 / 23.82 | element 5 |
| 13 | 14.003 | 0.3 | air |  |
| 14 | 14.451 | 4.7 | 1.51728 / 69.43 | element 6 |
| 15 | -21.067 | 0.2 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | -80.435 | 4.4 | 1.84666 / 23.82 | element 7, asphere |
| 18 | -25.446 | 3.3 | air | asphere |
| 19 | -14.082 | 1.302 | 1.744 / 44.93 | element 8 |
| 20 | 119.136 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -9.5844E-07 | 4.35E-09 | -7.593E-11 | 4.0266E-13 | -8.8228E-16 |
| 5 | 0 | 1.5591E-05 | 4.6875E-08 | -9.357E-12 | -8.5301E-13 | -2.7882E-15 |
| 8 | 0 | 3.0441E-05 | 5.8747E-08 | 2.3924E-09 | -1.2474E-11 | -2.9758E-14 |
| 15 | 0 | 7.3939E-06 | 4.5904E-07 | -1.6826E-08 | 2.3028E-10 | -3.003E-14 |
| 17 | 0 | 4.9253E-06 | -1.0596E-07 | 4.3371E-09 | -2.2541E-11 | -1.1971E-14 |
| 18 | 0 | -1.8625E-05 | -1.1558E-07 | 1.9965E-09 | 7.0729E-12 | -1.2821E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 87.3 | mm | 0.349 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 19 is printed as -44.082 and taken as -14.082
  (embodiment 3 has -14.620, and US6002526A prints the same table with -14.082); then both focal
  lengths follow within 0.02 %.
- The long end (178.0 mm) is left out: its printed spaces d4 36.500, d8 0.995 and d16 2.700 give
  174.2 mm, and their sum is 0.6 mm less than the printed sum of all distances, 82.632.
- A12 of surface 18 is printed as -0.12821 x 1012 and read as x 10^-12.
- The table has a plane plate, 11 mm thick, in front of the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
