# Zoom lens, 6 elements, 36 to 102 mm, f/4.6 to 5.65

- lens: US5257135A/embodiment-2
- source: US5257135A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 4.6 to 5.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 6
elements and 9 aspheric surfaces. The focal length is 36 to 102 mm at f/4.6 to 5.65. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d13 |
|---|---|---|---|---|---|
| 1 | 36 | 4.6 | 0.95 | 19.654 | 47.37593 |
| 2 | 60.6 | 5.2 | 13.217 | 10.438 | 56.59116 |
| 3 | 102 | 5.65 | 24.172 | 1.5 | 65.53355 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.882 | 1.9 | 1.762 / 40.36 | element 1 |
| 2 | 28.691 | 2.2 | air | asphere |
| 3 | 25.391 | 6.3 | 1.6583 / 58.52 | element 2, asphere |
| 4 | -97.697 | d4 | air | asphere |
| 5 | -301.618 | 1.5 | 1.7545 / 51.57 | element 3, asphere |
| 6 | 13.366 | 4.7 | air |  |
| 7 | 56.455 | 4 | 1.7552 / 27.51 | element 4, asphere |
| 8 | 639.492 | d8 | air | asphere |
| 9 | infinity | 2 | air | stop |
| 10 | 17.15 | 6.5 | 1.618 / 63.39 | element 5, asphere |
| 11 | -42.545 | 5.45 | air |  |
| 12 | -46.238 | 4.7 | 1.84666 / 23.82 | element 6, asphere |
| 13 | 101.481 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 6.4627E-06 | 8.1225E-09 | -3.0097E-11 | 0 | 0 |
| 3 | 0 | -1.2816E-06 | 3.6498E-09 | -4.2964E-11 | 0 | 0 |
| 4 | 0 | -4.6096E-06 | 9.1871E-09 | -1.2292E-11 | 0 | 0 |
| 5 | 0 | 1.7482E-05 | -3.0678E-07 | 2.073E-09 | -1.01E-11 | 2.52E-14 |
| 7 | 0 | -7.022E-05 | 2.6665E-07 | -1.3127E-10 | -2.34E-11 | 4.95E-14 |
| 8 | 0 | -8.4297E-05 | 1.8892E-07 | -2.1607E-09 | -3.0123E-12 | -3.5247E-15 |
| 10 | 0 | -1.8252E-05 | 2.5899E-08 | -1.8E-09 | 1.0313E-11 | -1.6795E-14 |
| 12 | 0 | 2.62E-05 | 9.821E-08 | 2.7905E-10 | 0 | 0 |
| 13 | 0 | 8.0376E-05 | 2.625E-07 | 1.4932E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
