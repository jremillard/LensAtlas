# Zoom lens, 19 elements, 8.492 to 83.377 mm

- lens: US4284331A/embodiment-2
- source: US4284331A
- example: the second lens table in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.492 to 83.377
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Photographic objective having a focusing
control with prevention of change in angular field of view". It has 19 elements with spherical
surfaces only. The focal length is 8.492 to 83.377 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 23.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d14 | d19 | d22 | d35 |
|---|---|---|---|---|---|
| 1 | 8.492 | 1.8032 | 52.18879 | 1.77543 | 57.48019 |
| 2 | 83.377 | 50.9916 | 3.0181 | 1.7577 | 57.47982 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.25948 | 2.2 | 1.6968 / 55.5 | element 1 |
| 2 | 37.73167 | 18.58761 | air |  |
| 3 | -280.89411 | 2.2 | 1.64 / 60.1 | element 2 |
| 4 | 96.30269 | 0.2 | air |  |
| 5 | 62.74863 | 5.42088 | 1.7552 / 27.5 | element 3 |
| 6 | 114.97174 | 6.93229 | air |  |
| 7 | -553.02689 | 6.05204 | 1.64 / 60.1 | element 4 |
| 8 | -76.27086 | 9.98259 | air |  |
| 9 | 107.68714 | 2 | 1.84666 / 23.9 | element 5 |
| 10 | 46.1343 | 0.29994 | air |  |
| 11 | 47.39395 | 10.69966 | 1.64 / 60.1 | element 6 |
| 12 | 1428.24032 | 0.2 | air |  |
| 13 | 73.81803 | 8.20348 | 1.64 / 60.1 | element 7 |
| 14 | -141.77073 | d14 | air |  |
| 15 | 162.69035 | 1.2 | 1.816 / 46.6 | element 8 |
| 16 | 26.88685 | 4 | air |  |
| 17 | -31.0828 | 1.52 | 1.816 / 46.6 | element 9 |
| 18 | 23.70423 | 4 | 1.92286 / 21.3 | element 10 |
| 19 | 138.46255 | d19 | air |  |
| 20 | -34.5928 | 1 | 1.8061 / 40.9 | element 11 |
| 21 | 29.19656 | 4.02 | 1.80518 / 25.4 | element 12 |
| 22 | -402.54309 | d22 | air |  |
| 23 | infinity | 1.93539 | air | stop |
| 24 | -471.43668 | 3.72034 | 1.7552 / 27.5 | element 13 |
| 25 | -48.24355 | 0.2 | air |  |
| 26 | 672.2354 | 8.59918 | 1.48749 / 70.1 | element 14 |
| 27 | -19.86115 | 1.6 | 1.834 / 37.2 | element 15 |
| 28 | -41.03616 | 26.18967 | air |  |
| 29 | -315.04592 | 6.70559 | 1.60311 / 60.7 | element 16 |
| 30 | -44.49483 | 0.2 | air |  |
| 31 | 77.8752 | 2 | 1.80518 / 25.4 | element 17 |
| 32 | 32.31798 | 9.4927 | 1.48749 / 70.1 | element 18 |
| 33 | -136.69257 | 0.2 | air |  |
| 34 | 68.48806 | 4.84732 | 1.48749 / 70.1 | element 19 |
| 35 | 294.546 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.492 | mm | 0.034 | printed | the second lens table in text.md |
| f_2 | focal length | position 2 | 83.377 | mm | 0.334 | printed | the second lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the indexes with two decimals only. Together with the printed Abbe numbers they
  name one glass each, and the full index of that glass is used here. With them both focal lengths
  fit within 0.01 % and the image stays in place, which proves the choice.
- The table was read by an AI from the text of the patent and traced before it was taken.
