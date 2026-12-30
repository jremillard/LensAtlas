# Zoom lens, 17 elements, 36 to 195 mm, f/3.6 to 4.6

- lens: US4494828A/embodiment-12
- source: US4494828A
- example: TABLE 12, Embodiment 12 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 195
- f_number: 3.6 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system of relatively high
zoom ratio ranging to wide angle photography". It has 17 elements with spherical surfaces only. The
focal length is 36 to 195 mm at f/3.6 to 4.6. The table gives 3 positions.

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

| position | focal length | F-number | d5 | d15 | d21 | d30 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 1 | 25.941 | 12 | 57.71771 |
| 2 | 100 | not given | 24.47 | 11.902 | 2.57 | 81.18119 |
| 3 | 195 | 4.6 | 34.847 | 1.5 | 2.595 | 91.54896 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.897 | 2 | 1.84666 / 23.88 | element 1 |
| 2 | 59.231 | 8 | 1.618 / 63.45 | element 2 |
| 3 | -698.391 | 0.1 | air |  |
| 4 | 53.334 | 4.6 | 1.7545 / 51.57 | element 3 |
| 5 | 192.21 | d5 | air |  |
| 6 | 69.484 | 1.2 | 1.7725 / 49.77 | element 4 |
| 7 | 17.324 | 6.2 | air |  |
| 8 | -71.332 | 3.3 | 1.75 / 25.14 | element 5 |
| 9 | -24.402 | 1 | 1.7545 / 51.57 | element 6 |
| 10 | 59.621 | 0.1 | air |  |
| 11 | 31.909 | 3.3 | 1.75 / 25.14 | element 7 |
| 12 | -134.008 | 0.8 | 1.74 / 28.26 | element 8 |
| 13 | 152.542 | 3 | air |  |
| 14 | -25.1 | 1 | 1.618 / 63.45 | element 9 |
| 15 | -62.615 | d15 | air |  |
| 16 | 220.689 | 3 | 1.51823 / 58.96 | element 10 |
| 17 | -51.428 | 0.1 | air |  |
| 18 | 48.815 | 4.6 | 1.51823 / 58.96 | element 11 |
| 19 | -32.041 | 0.4 | air |  |
| 20 | -32.066 | 1 | 1.84666 / 23.88 | element 12 |
| 21 | -194.356 | d21 | air |  |
| 22 | 52.343 | 7.04 | 1.65446 / 33.86 | element 13 |
| 23 | -42.545 | 1.35 | 1.85 / 40.51 | element 14 |
| 24 | -87.512 | 10.73 | air |  |
| 25 | -190.415 | 3.841 | 1.834 / 37.05 | element 15 |
| 26 | 31.51 | 3.553 | air |  |
| 27 | -245.549 | 5.05 | 1.4952 / 79.74 | element 16 |
| 28 | -42.958 | 0.1 | air |  |
| 29 | 42.437 | 3.4 | 1.4952 / 79.74 | element 17 |
| 30 | -359.602 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 12, Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE 12, Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE 12, Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
