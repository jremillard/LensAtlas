# Zoom lens, 14 elements, 22.51 to 215.46 mm, f/4.6 to 7.2

- lens: US6010537A/embodiment-2
- source: US6010537A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.51 to 215.46
- f_number: 4.6 to 7.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensation
function". It has 14 elements and 5 aspheric surfaces. The focal length is 22.51 to 215.46 mm at
f/4.6 to 7.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 12.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 22.51 | 4.6 | not given | 0.836 | 14.97 | 7.896 | 18.390244 |
| 2 | 70.01 | 6.2 | not given | 34.003 | 6.662 | 3.23 | 40.300292 |
| 3 | 215.46 | 7.2 | not given | 58.967 | 0.612 | 2.219 | 64.039924 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.793 | 2.611 | 1.8335 / 21 | element 1 |
| 2 | 69.117 | 7.307 | 1.4931 / 83.58 | element 2 |
| 3 | 2587.322 | 0.1 | air |  |
| 4 | 57.723 | 4.935 | 1.4931 / 83.58 | element 3 |
| 5 | 127.503 | d5 | air |  |
| 6 | 44.87 | 0.85 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 13.694 | 6.909 | air |  |
| 8 | -34.456 | 0.85 | 1.7725 / 49.77 | element 5 |
| 9 | 423.481 | 0.1 | air |  |
| 10 | 28.647 | 2.822 | 1.8335 / 21 | element 6 |
| 11 | -177.318 | 1.954 | air |  |
| 12 | -22.331 | 0.85 | 1.7545 / 51.57 | element 7 |
| 13 | 370.501 | d13 | air |  |
| 14 | infinity | 0.1 | air | stop |
| 15 | 14.072 | 3.047 | 1.4931 / 83.58 | element 8 |
| 16 | -82.82 | 0.617 | air |  |
| 17 | 12.765 | 3.75 | 1.4931 / 83.58 | element 9 |
| 18 | 41.408 | 1.122 | air |  |
| 19 | 127.264 | 1.319 | 1.834 / 37.05 | element 10, asphere |
| 20 | 18.577 | d20 | air | asphere |
| 21 | 24.782 | 3.196 | 1.48749 / 70.44 | element 11 |
| 22 | -20.01 | 1.5 | 1.8335 / 21 | element 12 |
| 23 | -35.612 | 4.022 | air |  |
| 24 | -52.169 | 3.637 | 1.84666 / 23.82 | element 13, asphere |
| 25 | -20.109 | 1.277 | air | asphere |
| 26 | -15.605 | 0.85 | 1.7545 / 51.57 | element 14 |
| 27 | -183.819 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 8.44499E-06 | 6.35515E-09 | 2.01543E-12 | -1.43964E-13 | 1.7773E-15 |
| 19 | 0 | -4.0326E-05 | 2.67105E-07 | 1.25935E-09 | -1.98178E-11 | -4.74583E-13 |
| 20 | 0 | 8.21952E-05 | 7.47941E-07 | 7.0469E-09 | 2.44507E-11 | -4.77944E-13 |
| 24 | 0 | -5.15524E-05 | -4.21636E-07 | -1.89554E-09 | 7.16956E-11 | -1.77657E-12 |
| 25 | 0 | -3.25184E-05 | -3.70814E-07 | 2.56253E-09 | -4.27163E-11 | -3.13761E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.51 | mm | 0.09 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70.01 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 215.46 | mm | 0.862 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the plots of the lateral aberrations go up to this height.
