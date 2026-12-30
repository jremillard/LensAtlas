# Zoom lens, 15 elements, 12 to 72 mm, f/1.4

- lens: US4699474A/embodiment-1
- source: US4699474A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12 to 72
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 12 to 72 mm at f/1.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.065 behind surface 16, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d28 |
|---|---|---|---|---|---|
| 1 | 12 | 1.114 | 23.638 | 7.11 | 17.4063 |
| 2 | 28.73 | 16.256 | 6.655 | 8.95 | 17.40641 |
| 3 | 72 | 25.591 | 5.092 | 1.179 | 17.40632 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87 | 2 | 1.80518 / 25.5 | element 1 |
| 2 | 41.532 | 10.05 | 1.58913 / 61.3 | element 2 |
| 3 | -247.078 | 0.2 | air |  |
| 4 | 35.919 | 7.65 | 1.58913 / 61.3 | element 3 |
| 5 | 151.701 | d5 | air |  |
| 6 | 159.128 | 0.95 | 1.755 / 52.3 | element 4 |
| 7 | 15.375 | 4.38 | air |  |
| 8 | -26.89 | 0.8 | 1.6968 / 55.5 | element 5 |
| 9 | 19.555 | 3.35 | 1.80518 / 25.5 | element 6 |
| 10 | 5725.713 | d10 | air |  |
| 11 | -20.768 | 0.9 | 1.58913 / 61.3 | element 7 |
| 12 | -102.415 | d12 | air |  |
| 13 | -109.607 | 2.85 | 1.58913 / 61.3 | element 8 |
| 14 | -27.681 | 0.11 | air |  |
| 15 | 88.731 | 2.4 | 1.58913 / 61.3 | element 9 |
| 16 | -83.49 | 4.13 | air |  |
| 17 | 21.873 | 4.4 | 1.5168 / 64.2 | element 10 |
| 18 | -594.145 | 0.5 | air |  |
| 19 | 49.557 | 2.4 | 1.5168 / 64.2 | element 11 |
| 20 | 131.49 | 1.51 | air |  |
| 21 | -52.639 | 1.34 | 1.80518 / 25.5 | element 12 |
| 22 | 393.691 | 11.17 | air |  |
| 23 | 244.135 | 1.12 | 1.80518 / 25.5 | element 13 |
| 24 | 19.504 | 3.33 | air |  |
| 25 | 43.509 | 2.8 | 1.6968 / 55.5 | element 14 |
| 26 | -29.494 | 0.12 | air |  |
| 27 | 16.563 | 2.4 | 1.6968 / 55.5 | element 15 |
| 28 | 30.605 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.048 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 28.73 | mm | 0.115 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the fourth and the fifth lens unit, which is between
  surfaces 16 and 17, without a distance. The middle of the space is taken.
- The patent draws its curves with a glass plate of 6 mm (index 1.51680) in front of the image. It
  is not in the table and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
