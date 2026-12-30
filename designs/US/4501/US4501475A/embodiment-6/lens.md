# Zoom lens, 18 elements, 35.12 to 104.97 mm, f/3.5 to 4.5

- lens: US4501475A/embodiment-6
- source: US4501475A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.12 to 104.97
- f_number: 3.5 to 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Zoom lens". It has 18 elements
with spherical surfaces only. The focal length is 35.12 to 104.97 mm at f/3.5 to 4.5. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d22 | d28 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 35.12 | 3.5 | 2 | 31.67 | 7.86 | 0.2 | 35.32252 |
| 2 | 58.72 | 4 | 16.5 | 20.29 | 4.74 | 14.7 | 35.32625 |
| 3 | 104.97 | 4.5 | 30 | 6.5 | 5.02 | 28.2 | 35.3403 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1546.649 | 2 | 1.80518 / 25 | element 1 |
| 2 | 115.765 | 5 | 1.6223 / 53.2 | element 2 |
| 3 | -293.7 | 0.2 | air |  |
| 4 | 53.459 | 6 | 1.6968 / 55.5 | element 3 |
| 5 | 241.557 | d5 | air |  |
| 6 | 384.404 | 1.2 | 1.816 / 46.6 | element 4 |
| 7 | 18.799 | 6.55 | air |  |
| 8 | -71.048 | 2.3 | 1.80518 / 25.4 | element 5 |
| 9 | -38.523 | 1.2 | 1.816 / 46.6 | element 6 |
| 10 | 24025.37 | 0.2 | air |  |
| 11 | 34.507 | 2.5 | 1.80518 / 25.4 | element 7 |
| 12 | 90.541 | d12 | air |  |
| 13 | 42.406 | 4.5 | 1.62299 / 58.2 | element 8 |
| 14 | -21.548 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | -50.909 | 0.2 | air |  |
| 16 | 29.656 | 3 | 1.6968 / 55.5 | element 10 |
| 17 | -112.68 | 3.32 | air |  |
| 18 | 5325.193 | 2.5 | 1.80518 / 25.4 | element 11 |
| 19 | -29.859 | 1.2 | 1.816 / 46.6 | element 12 |
| 20 | 68.876 | 2.6 | air |  |
| 21 | -31.877 | 1 | 1.7859 / 44.2 | element 13 |
| 22 | 41.754 | d22 | air |  |
| 23 | -57.355 | 3 | 1.713 / 53.8 | element 14 |
| 24 | -26.48 | 1 | 1.80518 / 25.4 | element 15 |
| 25 | -29.914 | 0.2 | air |  |
| 26 | 268.952 | 1 | 1.834 / 37.2 | element 16 |
| 27 | 22.095 | 6.5 | 1.51633 / 64.1 | element 17 |
| 28 | -54.4 | d28 | air |  |
| 29 | 41.811 | 7 | 1.51633 / 64.1 | element 18 |
| 30 | 228.144 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.12 | mm | 0.14 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 58.72 | mm | 0.235 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 104.97 | mm | 0.42 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 15 is printed as -58.909. Used here: -50.909. With it
  the three focal lengths, the focal length 48.15 of the third group and the constant image distance
  fit; with the printed number they are 12 to 18 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
