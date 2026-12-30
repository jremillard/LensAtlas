# Zoom lens, 15 elements, 11.7 to 70 mm, f/1.4

- lens: US4699474A/embodiment-5
- source: US4699474A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.7 to 70
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 11.7 to 70 mm at f/1.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1.76 behind surface 16, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d28 |
|---|---|---|---|---|---|
| 1 | 11.7 | 1.179 | 25.878 | 5.314 | 17.5548 |
| 2 | 27.97 | 16.62 | 7.634 | 8.116 | 17.55176 |
| 3 | 70 | 26.246 | 4.812 | 1.313 | 17.55725 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.306 | 2 | 1.80518 / 25.5 | element 1 |
| 2 | 41.476 | 9.5 | 1.58913 / 61.3 | element 2 |
| 3 | -263.894 | 0.2 | air |  |
| 4 | 36.012 | 7.13 | 1.58913 / 61.3 | element 3 |
| 5 | 152.692 | d5 | air |  |
| 6 | 114.316 | 0.9 | 1.6968 / 55.5 | element 4 |
| 7 | 14.623 | 4.38 | air |  |
| 8 | -25.07 | 0.75 | 1.713 / 53.9 | element 5 |
| 9 | 18.793 | 3.1 | 1.80518 / 25.5 | element 6 |
| 10 | 393.796 | d10 | air |  |
| 11 | -18.938 | 0.9 | 1.5168 / 64.2 | element 7 |
| 12 | -83.031 | d12 | air |  |
| 13 | -76.108 | 2.65 | 1.58913 / 61.3 | element 8 |
| 14 | -25.077 | 0.1 | air |  |
| 15 | 68.383 | 3 | 1.5168 / 64.2 | element 9 |
| 16 | -63.516 | 3.52 | air |  |
| 17 | 20.716 | 4.35 | 1.5168 / 64.2 | element 10 |
| 18 | 16099.513 | 0.32 | air |  |
| 19 | 47.542 | 2.2 | 1.5168 / 64.2 | element 11 |
| 20 | 92.715 | 1.52 | air |  |
| 21 | -52.026 | 1.1 | 1.80518 / 25.5 | element 12 |
| 22 | 452.179 | 10.35 | air |  |
| 23 | 5545.522 | 1.03 | 1.80518 / 25.5 | element 13 |
| 24 | 19.999 | 2.99 | air |  |
| 25 | 47.672 | 2.85 | 1.713 / 53.9 | element 14 |
| 26 | -27.883 | 0.12 | air |  |
| 27 | 17.299 | 2.36 | 1.713 / 53.9 | element 15 |
| 28 | 33.033 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.7 | mm | 0.0468 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 27.97 | mm | 0.112 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the fourth and the fifth lens unit, which is between
  surfaces 16 and 17, without a distance. The middle of the space is taken.
- The patent draws its curves with a glass plate of 6 mm (index 1.51680) in front of the image. It
  is not in the table and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
