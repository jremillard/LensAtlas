# Zoom lens, 16 elements, 36 to 195 mm, f/4.1 to 4.6

- lens: US4494828A/embodiment-14
- source: US4494828A
- example: TABLE 14, Embodiment 14 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 195
- f_number: 4.1 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system of relatively high
zoom ratio ranging to wide angle photography". It has 16 elements with spherical surfaces only. The
focal length is 36 to 195 mm at f/4.1 to 4.6. The table gives 3 positions.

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

| position | focal length | F-number | d7 | d15 | d20 | d29 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 1 | 38.844 | 17.5 | 51.8929 |
| 2 | 100 | not given | 23.399 | 16.991 | 3.5 | 71.89434 |
| 3 | 195 | 4.6 | 30.691 | 1.5 | 1 | 89.89904 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.735 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 55.241 | 6 | 1.65844 / 50.88 | element 2 |
| 3 | 147.186 | 0.1 | air |  |
| 4 | 88.687 | 4 | 1.6968 / 55.43 | element 3 |
| 5 | 227.434 | 0.1 | air |  |
| 6 | 55.486 | 5.6 | 1.6968 / 55.43 | element 4 |
| 7 | 248.359 | d7 | air |  |
| 8 | 74.396 | 1.2 | 1.7545 / 51.57 | element 5 |
| 9 | 18.273 | 7 | air |  |
| 10 | -255.545 | 0.8 | 1.62135 / 61.28 | element 6 |
| 11 | 54.582 | 0.15 | air |  |
| 12 | 25.925 | 3.391 | 1.80518 / 25.43 | element 7 |
| 13 | 105.604 | 3.2 | air |  |
| 14 | -38.771 | 0.8 | 1.6968 / 56.47 | element 8 |
| 15 | 131.42 | d15 | air |  |
| 16 | 398.065 | 3 | 1.5168 / 64.12 | element 9 |
| 17 | -46.966 | 0.15 | air |  |
| 18 | 47.832 | 4 | 1.53241 / 51.54 | element 10 |
| 19 | -66.685 | 1.2 | 1.80518 / 25.43 | element 11 |
| 20 | 607.888 | d20 | air |  |
| 21 | 27.21 | 4 | 1.58144 / 40.83 | element 12 |
| 22 | 124.473 | 5 | air |  |
| 23 | -268.353 | 3.2 | 1.80741 / 31.59 | element 13 |
| 24 | 28.891 | 3 | air |  |
| 25 | -121.206 | 3 | 1.54072 / 47.22 | element 14 |
| 26 | -41.107 | 0.2 | air |  |
| 27 | 57.651 | 1.2 | 1.78831 / 47.32 | element 15 |
| 28 | 38.827 | 4.8 | 1.54072 / 47.22 | element 16 |
| 29 | -130.084 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 14, Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE 14, Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | TABLE 14, Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
