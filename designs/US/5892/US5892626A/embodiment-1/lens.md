# Zoom lens, 14 elements, 22.5 to 215 mm, f/4.6 to 7.2

- lens: US5892626A/embodiment-1
- source: US5892626A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 215
- f_number: 4.6 to 7.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 14 elements and 5
aspheric surfaces. The focal length is 22.5 to 215 mm at f/4.6 to 7.2. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.6 | not given | 1.717 | 19.123 | 7.257 | 1.642 | 21.003733 |
| 2 | 70 | 6.2 | not given | 24.13 | 8.367 | 1.491 | 2.757 | 44.190142 |
| 3 | 215 | 7.2 | not given | 41.976 | 0.7 | 0.3 | 1.843 | 68.81516 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.859 | 0.882 | 1.8335 / 21 | element 1 |
| 2 | 55.572 | 7.736 | 1.4931 / 83.58 | element 2 |
| 3 | -2271.798 | 0.1 | air |  |
| 4 | 46.472 | 4.844 | 1.4931 / 83.58 | element 3 |
| 5 | 115.339 | d5 | air |  |
| 6 | 45.349 | 0.8 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 13.212 | 5.421 | air |  |
| 8 | -47.823 | 0.8 | 1.7725 / 49.77 | element 5 |
| 9 | 98.4 | 0.135 | air |  |
| 10 | 20.531 | 2.553 | 1.8335 / 21 | element 6 |
| 11 | 188.17 | 1.642 | air |  |
| 12 | -24.922 | 0.8 | 1.7545 / 51.57 | element 7 |
| 13 | 79.319 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 12.726 | 5.074 | 1.4931 / 83.58 | element 8 |
| 16 | -37.243 | 0.1 | air |  |
| 17 | 15.914 | 3.245 | 1.4931 / 83.58 | element 9 |
| 18 | 42.775 | 1.518 | air |  |
| 19 | -22.329 | 2.846 | 1.834 / 37.05 | element 10, asphere |
| 20 | 148.898 | d20 | air | asphere |
| 21 | 34.202 | 5.317 | 1.48749 / 70.44 | element 11 |
| 22 | -20.709 | 4.362 | 1.8335 / 21 | element 12 |
| 23 | -27.977 | d23 | air |  |
| 24 | -36.504 | 1.562 | 1.84666 / 23.82 | element 13, asphere |
| 25 | -22.896 | 0.362 | air | asphere |
| 26 | -16.087 | 0.8 | 1.7545 / 51.57 | element 14 |
| 27 | -51.853 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 2.4332E-06 | 5.7078E-08 | -9.4297E-10 | 6.0023E-12 | -1.1892E-14 |
| 19 | 0 | -3.1582E-05 | 2.413E-07 | 3.0837E-10 | -2.0857E-11 | 3.2724E-13 |
| 20 | 0 | 5.7423E-05 | 4.7102E-07 | 1.819E-09 | 4.4363E-11 | 1.1794E-12 |
| 24 | 0 | -4.7924E-05 | -6.3526E-07 | -7.0042E-09 | 1.3014E-11 | -2.0401E-13 |
| 25 | 0 | -2.6464E-05 | -5.8484E-07 | -2.1942E-09 | -5.4208E-11 | 2.3108E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 215 | mm | 0.86 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint: A12 of surface 19 is printed with a minus sign, -3.27240E-13. With it the light on the
  axis does not come to a sharp focus at the long position (rms radius 0.063), with a plus sign it
  does (0.002). Embodiment 2, nearly the same lens, has a plus sign there.
