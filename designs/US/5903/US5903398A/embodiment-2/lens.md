# Zoom lens, embodiment 2, f/4 to 5.8

- lens: US5903398A/embodiment-2
- source: US5903398A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.3 to 201.8
- f_number: 4 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 71.3 to 201.8 mm at f/4 to 5.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d3 | d8 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 71.3 | 4 | 1.593 | 20.673 | 18.998 | 37.505 |
| 2 | 108.8 | not given | 20.657 | 13.76 | 18.234 | 45.182 |
| 3 | 201.8 | 5.8 | 39.794 | 1.282 | 19.006 | 56.888 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.878 | 1.6 | 1.80518 / 25.46 | element 1 |
| 2 | 43.442 | 5.63 | 1.65844 / 50.85 | element 2 |
| 3 | -336.239 | d3 | air |  |
| 4 | -321.811 | 1.2 | 1.63854 / 55.45 | element 3 |
| 5 | 19.952 | 3.43 | 1.80518 / 25.46 | element 4 |
| 6 | 53.67 | 2.11 | air |  |
| 7 | -52.988 | 1 | 1.7725 / 49.62 | element 5 |
| 8 | 97.11 | d8 | air |  |
| 9 | 71.995 | 3.26 | 1.51155 / 67.67 | element 6 |
| 10 | -71.995 | 0.15 | air |  |
| 11 | 47.309 | 4.5 | 1.5168 / 64.2 | element 7 |
| 12 | -47.309 | 1.1 | 1.83606 / 24.25 | element 8 |
| 13 | 6110.308 | 0.15 | air |  |
| 14 | 44.902 | 2.6 | 1.5168 / 64.2 | element 9 |
| 15 | 509.906 | 1.43 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | infinity | 12.45 | air |  |
| 18 | 66.812 | 3.43 | 1.64769 / 33.84 | element 10 |
| 19 | -37.447 | 1.1 | 1.63854 / 55.45 | element 11 |
| 20 | -160.955 | 2.5 | air |  |
| 21 | -24.353 | 1.1 | 1.7725 / 49.62 | element 12 |
| 22 | -134.811 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.3 | mm | 0.285 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.505 | mm | 0.4278 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 108.8 | mm | 0.435 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.182 | mm | 0.6528 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 201.8 | mm | 0.807 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 56.888 | mm | 1.2108 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has two plane surfaces, 16 and 17, without saying what they are. One of them is probably
  the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
