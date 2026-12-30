# Zoom lens, 15 elements, 35.9 to 145.5 mm, f/3.6 to 4.6

- lens: US4494828A/embodiment-15
- source: US4494828A
- example: TABLE 15, Embodiment 15 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9 to 145.5
- f_number: 3.6 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system of relatively high
zoom ratio ranging to wide angle photography". It has 15 elements with spherical surfaces only. The
focal length is 35.9 to 145.5 mm at f/3.6 to 4.6. The table gives 3 positions.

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
| 1 | 35.9 | 3.6 | 0.8 | 20.356 | 11.3 | 54.3062 |
| 2 | 70 | not given | 15.714 | 10.888 | 5.854 | 69.21966 |
| 3 | 145.5 | 4.6 | 28.905 | 1 | 2.552 | 82.40892 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.29 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 51.813 | 8.5 | 1.618 / 63.45 | element 2 |
| 3 | -1263.168 | 0.15 | air |  |
| 4 | 55.317 | 5.3 | 1.7725 / 49.77 | element 3 |
| 5 | 282.255 | d5 | air |  |
| 6 | 128.508 | 1.2 | 1.7725 / 49.77 | element 4 |
| 7 | 18.068 | 5.2 | air |  |
| 8 | -98.383 | 3 | 1.75 / 25.14 | element 5 |
| 9 | -24.39 | 1.1 | 1.7545 / 51.57 | element 6 |
| 10 | 69.544 | 0.1 | air |  |
| 11 | 30.92 | 2.2 | 1.80518 / 25.43 | element 7 |
| 12 | 108.083 | 2.6 | air |  |
| 13 | -29.144 | 1.1 | 1.62135 / 61.28 | element 8 |
| 14 | -92.923 | d14 | air |  |
| 15 | 97.931 | 3 | 1.5168 / 64.12 | element 9 |
| 16 | -59.862 | 0.142 | air |  |
| 17 | 60.33 | 4 | 1.5168 / 64.12 | element 10 |
| 18 | -40.504 | 1 | air |  |
| 19 | -33.013 | 1.017 | 1.80518 / 25.43 | element 11 |
| 20 | -171.775 | d20 | air |  |
| 21 | 32.419 | 6.084 | 1.60323 / 42.3 | element 12 |
| 22 | -59.807 | 6.981 | air |  |
| 23 | -40.131 | 2.703 | 1.834 / 37.05 | element 13 |
| 24 | 32.306 | 1.933 | air |  |
| 25 | -236.076 | 3.052 | 1.5168 / 64.12 | element 14 |
| 26 | -31.095 | 0.142 | air |  |
| 27 | 49.978 | 3.5 | 1.5168 / 64.12 | element 15 |
| 28 | -96.905 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | TABLE 15, Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | TABLE 15, Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 145.5 | mm | 0.582 | printed | TABLE 15, Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
