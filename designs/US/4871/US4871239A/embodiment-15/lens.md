# Zoom lens, 12 elements, 28.8 to 82.5 mm, f/3.6 to 4.65

- lens: US4871239A/embodiment-15
- source: US4871239A
- example: Embodiment 15 in text.md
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
| 1 | 28.8 | 3.6 | 0.89 | 11.199 | 7.148 | 39.31258 |
| 2 | 50 | 4.1 | 11.17 | 5.161 | 5.348 | 50.75586 |
| 3 | 82.5 | 4.65 | 21.51 | 1 | 4.348 | 59.32273 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.412 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 56.543 | 6.2 | 1.6583 / 58.52 | element 2 |
| 3 | 500 | 0.1 | air |  |
| 4 | 39.704 | 6 | 1.6583 / 58.52 | element 3 |
| 5 | 121.265 | d5 | air |  |
| 6 | 66.307 | 1.3 | 1.807 / 39.71 | element 4 |
| 7 | 13.397 | 6.191 | air |  |
| 8 | -55.029 | 1 | 1.78831 / 47.32 | element 5, asphere |
| 9 | 30.996 | 0.422 | air |  |
| 10 | 23.183 | 5 | 1.78472 / 25.75 | element 6 |
| 11 | -36.546 | 1.799 | air |  |
| 12 | -24.042 | 1 | 1.713 / 53.93 | element 7 |
| 13 | 1055.33 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 26.071 | 2.983 | 1.72 / 50.31 | element 8 |
| 16 | -108.167 | 0.221 | air |  |
| 17 | 20.358 | 4.7 | 1.56883 / 56.04 | element 9 |
| 18 | -23.232 | 0.2 | air |  |
| 19 | -21.721 | 1.97 | 1.80741 / 31.59 | element 10 |
| 20 | 22.196 | d20 | air |  |
| 21 | 35.768 | 6 | 1.66998 / 39.23 | element 11 |
| 22 | -19.696 | 1.598 | air |  |
| 23 | -22.863 | 1.287 | 1.84666 / 23.83 | element 12, asphere |
| 24 | -86.324 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 2.8349E-06 | 0 | 0 | 0 | 0 |
| 23 | 0 | -2.94E-05 | -1.0147E-07 | -2.9796E-10 | 3.4122E-12 | -1.8454E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
