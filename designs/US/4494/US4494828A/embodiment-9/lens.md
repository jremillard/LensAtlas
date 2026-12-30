# Zoom lens, 15 elements, 35.9 to 102.7 mm, f/3.6

- lens: US4494828A/embodiment-9
- source: US4494828A
- example: TABLE 9, Embodiment 9 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9 to 102.7
- f_number: 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system of relatively high
zoom ratio ranging to wide angle photography". It has 15 elements with spherical surfaces only. The
focal length is 35.9 to 102.7 mm at f/3.6. The table gives 3 positions.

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

| position | focal length | F-number | d5 | d14 | d19 | d27 |
|---|---|---|---|---|---|---|
| 1 | 35.9 | 3.6 | 1 | 15.067 | 8.155 | 53.80021 |
| 2 | 60 | 3.6 | 12.505 | 8.064 | 4.155 | 63.79898 |
| 3 | 102.7 | 3.6 | 24.288 | 1.501 | 1.655 | 67.90018 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.667 | 2 | 1.80518 / 25.46 | element 1 |
| 2 | 54.054 | 6.2 | 1.691 / 54.75 | element 2 |
| 3 | -4219.406 | 0.186 | air |  |
| 4 | 45.669 | 4.8 | 1.691 / 54.75 | element 3 |
| 5 | 185.307 | d5 | air |  |
| 6 | 87.438 | 1.5 | 1.7545 / 51.57 | element 4 |
| 7 | 15.312 | 3.6 | air |  |
| 8 | -475.561 | 1.5 | 1.6968 / 55.52 | element 5 |
| 9 | 36.452 | 0.5 | air |  |
| 10 | 22.902 | 3.5 | 1.80518 / 25.43 | element 6 |
| 11 | 311.71 | 1.3 | air |  |
| 12 | -34.414 | 1 | 1.72 / 50.31 | element 7 |
| 13 | 20 | 3 | 1.807 / 39.75 | element 8 |
| 14 | 88.423 | d14 | air |  |
| 15 | 94.309 | 3.5 | 1.58913 / 61.11 | element 9 |
| 16 | -70.626 | 0.15 | air |  |
| 17 | 34.234 | 3 | 1.53241 / 51.54 | element 10 |
| 18 | -100 | 1.5 | 1.80518 / 25.43 | element 11 |
| 19 | 143.605 | d19 | air |  |
| 20 | 26.274 | 3.484 | 1.60565 / 37.81 | element 12 |
| 21 | 113.387 | 4.239 | air |  |
| 22 | -56.891 | 4.521 | 1.80518 / 25.43 | element 13 |
| 23 | 30.792 | 1.822 | air |  |
| 24 | -194.584 | 3.431 | 1.56994 / 48.06 | element 14 |
| 25 | -28.877 | 0.2 | air |  |
| 26 | 41.681 | 4.67 | 1.57616 / 41.42 | element 15 |
| 27 | -117.383 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | TABLE 9, Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | TABLE 9, Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 102.7 | mm | 0.411 | printed | TABLE 9, Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
