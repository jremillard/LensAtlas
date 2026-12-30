# Zoom lens, 15 elements, 35.9 to 131.5 mm, f/3.6 to 4.6

- lens: US4494828A/embodiment-17
- source: US4494828A
- example: TABLE 17, Embodiment 17 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9 to 131.5
- f_number: 3.6 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system of relatively high
zoom ratio ranging to wide angle photography". It has 15 elements with spherical surfaces only. The
focal length is 35.9 to 131.5 mm at f/3.6 to 4.6. The table gives 3 positions.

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
| 1 | 35.9 | 3.6 | 0.8 | 19.357 | 9.5 | 51.29974 |
| 2 | 70 | not given | 14.519 | 9.96 | 5.178 | 65.01739 |
| 3 | 131.5 | 4.6 | 24.858 | 1 | 3.789 | 75.35727 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.29 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 50 | 8.4 | 1.618 / 63.45 | element 2 |
| 3 | -1116.918 | 0.15 | air |  |
| 4 | 49.222 | 5.8 | 1.7725 / 49.77 | element 3 |
| 5 | 264.28 | d5 | air |  |
| 6 | 251.256 | 1.2 | 1.7725 / 49.77 | element 4 |
| 7 | 16.424 | 5.4 | air |  |
| 8 | -77.83 | 2.8 | 1.80518 / 25.43 | element 5 |
| 9 | -24.39 | 1.1 | 1.7725 / 49.77 | element 6 |
| 10 | 66.861 | 0.1 | air |  |
| 11 | 29.323 | 2.2 | 1.80518 / 25.43 | element 7 |
| 12 | 99.974 | 2.7 | air |  |
| 13 | -29.114 | 1.1 | 1.5168 / 64.12 | element 8 |
| 14 | -65.39 | d14 | air |  |
| 15 | 84.052 | 2.5 | 1.5168 / 64.12 | element 9 |
| 16 | -61.039 | 0.142 | air |  |
| 17 | 50.927 | 3.5 | 1.5168 / 64.12 | element 10 |
| 18 | -48.381 | 0.4 | air |  |
| 19 | -40.239 | 1.2 | 1.80518 / 25.43 | element 11 |
| 20 | -277.612 | d20 | air |  |
| 21 | 28.906 | 6.025 | 1.58267 / 46.43 | element 12 |
| 22 | -75.104 | 6.844 | air |  |
| 23 | -41.033 | 2.637 | 1.834 / 37.05 | element 13 |
| 24 | 28.47 | 1.933 | air |  |
| 25 | -556.538 | 3.052 | 1.5168 / 64.12 | element 14 |
| 26 | -31.915 | 0.142 | air |  |
| 27 | 49.949 | 3.5 | 1.5168 / 64.12 | element 15 |
| 28 | -102.528 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | TABLE 17, Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | TABLE 17, Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 131.5 | mm | 0.526 | printed | TABLE 17, Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
