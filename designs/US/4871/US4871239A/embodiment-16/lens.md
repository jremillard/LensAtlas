# Zoom lens, 12 elements, 28.8 to 82.5 mm, f/3.6 to 4.65

- lens: US4871239A/embodiment-16
- source: US4871239A
- example: Embodiment 16 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 3.6 to 4.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for minimal lens
system length and minimal aberrations". It has 12 elements and 2 aspheric surfaces. The focal length
is 28.8 to 82.5 mm at f/3.6 to 4.65. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 0.89 | 11.267 | 7.2 | 39.36011 |
| 2 | 50 | 4.1 | 11.178 | 5.186 | 5.4 | 50.8425 |
| 3 | 82.5 | 4.65 | 21.498 | 1 | 4.4 | 59.43018 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.265 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 57.711 | 6.2 | 1.6583 / 58.52 | element 2 |
| 3 | 500 | 0.1 | air |  |
| 4 | 39.414 | 6 | 1.6583 / 58.52 | element 3 |
| 5 | 114.251 | d5 | air |  |
| 6 | 61.449 | 1.3 | 1.807 / 39.71 | element 4 |
| 7 | 13.165 | 6.35 | air |  |
| 8 | -49.803 | 1 | 1.78831 / 47.32 | element 5 |
| 9 | 34.408 | 0.467 | air | asphere |
| 10 | 24.295 | 5 | 1.78472 / 25.75 | element 6 |
| 11 | -39.609 | 1.94 | air |  |
| 12 | -26.188 | 1 | 1.713 / 53.93 | element 7 |
| 13 | 774.359 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 26.037 | 2.983 | 1.72 / 50.31 | element 8 |
| 16 | -106.525 | 0.221 | air |  |
| 17 | 20.699 | 4.7 | 1.56883 / 56.04 | element 9 |
| 18 | -22.164 | 0.2 | air |  |
| 19 | -20.827 | 1.97 | 1.80741 / 31.59 | element 10 |
| 20 | 23.012 | d20 | air |  |
| 21 | 37.885 | 6 | 1.66998 / 39.23 | element 11 |
| 22 | -19.024 | 1.646 | air |  |
| 23 | -20.877 | 1.287 | 1.80518 / 25.43 | element 12, asphere |
| 24 | -78.598 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | -2.9402E-06 | 1.5998E-08 | 0 | 0 | 0 |
| 23 | 0 | -2.9608E-05 | -1.0561E-07 | -3.1618E-10 | 3.4007E-12 | -1.86E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
