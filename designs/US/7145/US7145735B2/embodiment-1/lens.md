# Macro lens, 14 elements, 180 mm, f/3.6

- lens: US7145735B2/embodiment-1
- source: US7145735B2
- example: Numerical embodiment 1 in text.md
- type: macro lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 146.93 to 183.56
- wavelength_um: 0.5876
- reading: AI

## Description

A macro lens by Canon Kabushiki Kaisha from the patent "Image pickup optical system and camera
having it". It has 14 elements with spherical surfaces only. The focal length is 146.93 to 183.56
mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 6.8 degrees.
- Image plane: at the paraxial focus for a far object; the table does not print its distance. It is
  the last thickness, the same at all three positions.

| position | focal length | object distance | d13 | d18 | d19 | d24 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 180 | infinity | 0.28 | 20.34 | 34.28 | 17.14 | 67.665 |
| 2 | 183.56 | 415.93 | 10.9 | 9.72 | 23.81 | 27.62 | 67.665 |
| 3 | 146.93 | 248.39 | 19.08 | 1.54 | 5.23 | 46.19 | 67.665 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 260.038 | 6 | 1.51633 / 64.1 | element 1 |
| 2 | -112.322 | 0.2 | air |  |
| 3 | 94.925 | 5.61 | 1.497 / 81.5 | element 2 |
| 4 | -452.442 | 2.15 | air |  |
| 5 | -134.846 | 2.7 | 1.834 / 37.2 | element 3 |
| 6 | 759.65 | 0.2 | air |  |
| 7 | 96.4 | 4.5 | 1.497 / 81.5 | element 4 |
| 8 | 293.895 | 21.78 | air |  |
| 9 | 57.808 | 2.5 | 1.84666 / 23.8 | element 5 |
| 10 | 40.674 | 0.81 | air |  |
| 11 | 48.558 | 5.59 | 1.60311 / 60.6 | element 6 |
| 12 | -202.644 | 2 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -543.534 | 1.8 | 1.83481 / 42.7 | element 7 |
| 15 | 37.688 | 3.7 | air |  |
| 16 | -71.688 | 1.6 | 1.66672 / 48.3 | element 8 |
| 17 | 34.428 | 4.15 | 1.84666 / 23.8 | element 9 |
| 18 | 1298.215 | d18 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 93.163 | 2.8 | 1.7725 / 49.6 | element 10 |
| 21 | -3659.44 | 0.15 | air |  |
| 22 | 75.307 | 5.5 | 1.713 / 53.9 | element 11 |
| 23 | -56.399 | 2 | 1.60342 / 38 | element 12 |
| 24 | 43.279 | d24 | air |  |
| 25 | infinity | 11.36 | air |  |
| 26 | -35.806 | 3 | 1.84666 / 23.8 | element 13 |
| 27 | -41.979 | 0.15 | air |  |
| 28 | 89.44 | 4 | 1.713 / 53.9 | element 14 |
| 29 | 1749.209 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 180 | mm | 0.72 | printed | Numerical embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 67.665 | mm | 1.08 | printed | Numerical embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 67.665 | mm | 0.006 | printed | Numerical embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 67.665 | mm | 0.006 | printed | Numerical embodiment 1 in text.md |
| m2 | magnification | position 2 | -0.5 |  | 0.003 | printed | Numerical embodiment 1 |
| m3 | magnification | position 3 | -1 |  | 0.005 | printed | Numerical embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications 0, 0.5 and 1.0 of the three positions but no object
  distances. The object distances here are calculated so that the image stays in the same plane; the
  magnifications then are -0.500 and -1.000.
- The table was read by an AI from the text of the patent and traced before it was taken.
