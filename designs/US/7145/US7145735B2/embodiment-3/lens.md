# Macro lens, 14 elements, 180 mm, f/3.6

- lens: US7145735B2/embodiment-3
- source: US7145735B2
- example: Numerical embodiment 3 in text.md
- type: macro lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 114 to 180
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Canon Kabushiki Kaisha from the patent "Image pickup optical system and camera
having it". It has 14 elements with spherical surfaces only. The focal length is 114 to 180 mm. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 6.85 degrees.
- Image plane: at the paraxial focus for a far object; the table does not print its distance. It is
  the last thickness, the same at all three positions.

| position | focal length | object distance | d13 | d18 | d19 | d24 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 180 | infinity | 0.23 | 18.39 | 33.99 | 11.91 | 67.738 |
| 2 | 154.22 | 411.12 | 8.68 | 9.95 | 16.69 | 29.21 | 67.738 |
| 3 | 114 | 236.62 | 17.13 | 1.5 | 7.99 | 37.91 | 67.738 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 303.378 | 6 | 1.51633 / 64.1 | element 1 |
| 2 | -100.037 | 0.2 | air |  |
| 3 | 92.365 | 5.12 | 1.497 / 81.5 | element 2 |
| 4 | -662.541 | 2.15 | air |  |
| 5 | -120.011 | 2.7 | 1.834 / 37.2 | element 3 |
| 6 | 634.975 | 0.2 | air |  |
| 7 | 93.884 | 4.5 | 1.497 / 81.5 | element 4 |
| 8 | 985.781 | 21.72 | air |  |
| 9 | 57.309 | 2.5 | 1.84666 / 23.8 | element 5 |
| 10 | 38.196 | 0.54 | air |  |
| 11 | 42.54 | 5.65 | 1.60311 / 60.6 | element 6 |
| 12 | -225.872 | 2 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -729.521 | 1.8 | 1.83481 / 42.7 | element 7 |
| 15 | 33.568 | 4.02 | air |  |
| 16 | -67.338 | 1.6 | 1.66672 / 48.3 | element 8 |
| 17 | 32.442 | 4.52 | 1.84666 / 23.8 | element 9 |
| 18 | -712.77 | d18 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | -75.809 | 2.8 | 1.7725 / 49.6 | element 10 |
| 21 | -64.772 | 0.15 | air |  |
| 22 | 293.088 | 6 | 1.713 / 53.9 | element 11 |
| 23 | -35.012 | 2 | 1.60342 / 38 | element 12 |
| 24 | -212.822 | d24 | air |  |
| 25 | infinity | 11.36 | air |  |
| 26 | -50.101 | 3 | 1.84666 / 23.8 | element 13 |
| 27 | -73.782 | 0.15 | air |  |
| 28 | 92.464 | 4 | 1.713 / 53.9 | element 14 |
| 29 | 266.314 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | Numerical embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 67.738 | mm | 1.08 | printed | Numerical embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 67.738 | mm | 0.006 | printed | Numerical embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 67.738 | mm | 0.006 | printed | Numerical embodiment 3 in text.md |
| m2 | magnification | position 2 | -0.5 |  | 0.003 | printed | Numerical embodiment 3 |
| m3 | magnification | position 3 | -1 |  | 0.005 | printed | Numerical embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications 0, 0.5 and 1.0 of the three positions but no object
  distances. The object distances here are calculated so that the image stays in the same plane; the
  magnifications then are -0.500 and -1.001.
- The table was read by an AI from the text of the patent and traced before it was taken.
