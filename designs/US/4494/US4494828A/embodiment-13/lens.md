# Zoom lens, 17 elements, 36 to 195 mm, f/3.6 to 4.6

- lens: US4494828A/embodiment-13
- source: US4494828A
- example: TABLE 13, Embodiment 13 in text.md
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

| position | focal length | F-number | d6 | d15 | d21 | d31 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 0.827 | 35.955 | 17.5 | 62.59112 |
| 2 | 100 | not given | 23.56 | 16.185 | 3.5 | 82.58979 |
| 3 | 195 | 4.6 | 31.665 | 2 | 1 | 100.5874 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.226 | 2 | 1.84666 / 23.88 | element 1 |
| 2 | 53.379 | 0.5 | air |  |
| 3 | 53.273 | 11 | 1.691 / 54.75 | element 2 |
| 4 | -1485.309 | 0.1 | air |  |
| 5 | 63.508 | 5.7 | 1.801 / 46.54 | element 3 |
| 6 | 252.056 | d6 | air |  |
| 7 | 106.967 | 1.2 | 1.7545 / 51.57 | element 4 |
| 8 | 20.059 | 6.6 | air |  |
| 9 | -120.952 | 0.8 | 1.618 / 63.45 | element 5 |
| 10 | 65.839 | 0.15 | air |  |
| 11 | 30.303 | 3.391 | 1.84666 / 23.88 | element 6 |
| 12 | 95.566 | 4.075 | air |  |
| 13 | -36.325 | 0.8 | 1.691 / 54.75 | element 7 |
| 14 | 48.78 | 2.5 | 1.75 / 25.14 | element 8 |
| 15 | 486.779 | d15 | air |  |
| 16 | 330.832 | 2.9 | 1.5168 / 64.12 | element 9 |
| 17 | -52.585 | 0.1 | air |  |
| 18 | 49.472 | 3.787 | 1.53241 / 51.54 | element 10 |
| 19 | -71.892 | 1 | air |  |
| 20 | -55.226 | 1 | 1.80518 / 25.43 | element 11 |
| 21 | 789.764 | d21 | air |  |
| 22 | 30.05 | 3.5 | 1.58267 / 46.43 | element 12 |
| 23 | 250.393 | 5.035 | air |  |
| 24 | -630.529 | 3.5 | 1.801 / 46.54 | element 13 |
| 25 | 30.609 | 3.694 | air |  |
| 26 | -129.507 | 2.4 | 1.51823 / 58.96 | element 14 |
| 27 | -40.228 | 0.1 | air |  |
| 28 | 52.91 | 1 | 1.85 / 40.51 | element 15 |
| 29 | 39.961 | 5.7 | 1.4952 / 79.74 | element 16 |
| 30 | -38.158 | 1 | 1.58144 / 40.83 | element 17 |
| 31 | -84.115 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 13, Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE 13, Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE 13, Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
