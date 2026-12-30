# Zoom lens, 12 elements, 36 to 97 mm, f/3.6 to 4.6

- lens: US4494828A/embodiment-4
- source: US4494828A
- example: TABLE 4, Embodiment 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 97
- f_number: 3.6 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system of relatively high
zoom ratio ranging to wide angle photography". It has 12 elements with spherical surfaces only. The
focal length is 36 to 97 mm at f/3.6 to 4.6. The table gives 3 positions.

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

| position | focal length | F-number | d5 | d13 | d23 |
|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 0.6 | 19.5 | 45.14538 |
| 2 | 60 | not given | 9.232 | 9.841 | 54.80423 |
| 3 | 97 | 4.6 | 17.282 | 1.627 | 63.01735 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 41.667 | 6 | 1.6968 / 55.5 | element 2 |
| 3 | 161.207 | 0.1 | air |  |
| 4 | 46.432 | 5 | 1.6968 / 55.5 | element 3 |
| 5 | 472.657 | d5 | air |  |
| 6 | 76.494 | 1.3 | 1.6779 / 55.4 | element 4 |
| 7 | 14.824 | 5 | air |  |
| 8 | -288.559 | 1 | 1.67 / 57.1 | element 5 |
| 9 | 30.217 | 0.1 | air |  |
| 10 | 21.171 | 3.3 | 1.80518 / 25.4 | element 6 |
| 11 | 581.057 | 1.85 | air |  |
| 12 | -27.987 | 1 | 1.6783 / 49 | element 7 |
| 13 | -315.766 | d13 | air |  |
| 14 | 306.401 | 3 | 1.5168 / 64.1 | element 8 |
| 15 | -31.017 | 0.15 | air |  |
| 16 | 31.608 | 3 | 1.51728 / 69.4 | element 9 |
| 17 | 155.965 | 0.1 | air |  |
| 18 | 16.937 | 3 | 1.51728 / 69.4 | element 10 |
| 19 | 41.363 | 3.1 | air |  |
| 20 | -90.315 | 3 | 1.80518 / 25.4 | element 11 |
| 21 | 19.765 | 4 | air |  |
| 22 | 149.356 | 4 | 1.60565 / 37.8 | element 12 |
| 23 | -25.469 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 4, Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | TABLE 4, Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | TABLE 4, Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
