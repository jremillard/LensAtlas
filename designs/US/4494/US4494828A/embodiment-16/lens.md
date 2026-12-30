# Zoom lens, 15 elements, 35.9 to 145 mm, f/3.6 to 4.6

- lens: US4494828A/embodiment-16
- source: US4494828A
- example: TABLE 16, Embodiment 16 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9 to 145
- f_number: 3.6 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system of relatively high
zoom ratio ranging to wide angle photography". It has 15 elements with spherical surfaces only. The
focal length is 35.9 to 145 mm at f/3.6 to 4.6. The table gives 3 positions.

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

| position | focal length | F-number | d5 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|
| 1 | 35.9 | 3.6 | 0.8 | 22.433 | 11 | 52.93503 |
| 2 | 70 | not given | 16.796 | 11.598 | 5.839 | 68.93302 |
| 3 | 145 | 4.6 | 31.265 | 1 | 1.968 | 83.40699 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.29 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 54.945 | 7 | 1.618 / 63.45 | element 2 |
| 3 | 7330.3 | 0.15 | air |  |
| 4 | 57.5 | 5 | 1.7725 / 49.77 | element 3 |
| 5 | 270.33 | d5 | air |  |
| 6 | 144.209 | 1.2 | 1.7725 / 49.77 | element 4 |
| 7 | 17.446 | 5.8 | air |  |
| 8 | -82.399 | 2.8 | 1.80518 / 25.43 | element 5 |
| 9 | -28.571 | 1.1 | 1.7725 / 49.77 | element 6 |
| 10 | 71.18 | 0.1 | air |  |
| 11 | 31.16 | 2.2 | 1.80518 / 25.43 | element 7 |
| 12 | 105.637 | 2.9 | air |  |
| 13 | -29.791 | 1.1 | 1.5168 / 64.12 | element 8 |
| 14 | -59.361 | d14 | air |  |
| 15 | 73.655 | 2.5 | 1.52133 / 51.06 | element 9 |
| 16 | -74.723 | 0.142 | air |  |
| 17 | 46.59 | 3.5 | 1.5168 / 64.12 | element 10 |
| 18 | -53.564 | 0.4 | air |  |
| 19 | -44.323 | 1.2 | 1.80518 / 25.43 | element 11 |
| 20 | -578.288 | d20 | air |  |
| 21 | 28.336 | 4.889 | 1.58267 / 46.43 | element 12 |
| 22 | -78.124 | 5.64 | air |  |
| 23 | -46.293 | 2.637 | 1.834 / 37.05 | element 13 |
| 24 | 27.351 | 2.142 | air |  |
| 25 | 11270.14 | 3.052 | 1.5168 / 64.12 | element 14 |
| 26 | -30.077 | 0.142 | air |  |
| 27 | 51.849 | 3 | 1.5168 / 64.12 | element 15 |
| 28 | -688.861 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | TABLE 16, Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | TABLE 16, Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 145 | mm | 0.58 | printed | TABLE 16, Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
