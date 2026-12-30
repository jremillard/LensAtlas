# Zoom lens, 12 elements, 71.7 to 204 mm, f/4

- lens: US4629292A/embodiment-5
- source: US4629292A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.7 to 204
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small telephoto zoom lens". It has 12 elements
with spherical surfaces only. The focal length is 71.7 to 204 mm at f/4. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|
| 1 | 71.7 | 2.38 | 33.118 | 13.654 | 58.318 |
| 2 | 120.941 | 25.521 | 21.431 | 2.2 | 58.318 |
| 3 | 204 | 39.24 | 1.718 | 8.194 | 58.318 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.293 | 2.5 | 1.76182 / 26.6 | element 1 |
| 2 | 65.116 | 6.5 | 1.58913 / 61.3 | element 2 |
| 3 | -1522.571 | 0.2 | air |  |
| 4 | 80.244 | 5 | 1.58913 / 61.3 | element 3 |
| 5 | -5708.864 | d5 | air |  |
| 6 | -333.96 | 3.6 | 1.84666 / 23.8 | element 4 |
| 7 | -39.227 | 1.5 | 1.713 / 53.9 | element 5 |
| 8 | 51.211 | 3.8 | air |  |
| 9 | -44.78 | 1.5 | 1.6968 / 55.5 | element 6 |
| 10 | 282.575 | d10 | air |  |
| 11 | 118.323 | 6.1 | 1.56883 / 56 | element 7 |
| 12 | -30.924 | 1.5 | 1.7552 / 27.5 | element 8 |
| 13 | -58.869 | d13 | air |  |
| 14 | 34.097 | 6.16 | 1.56883 / 56 | element 9 |
| 15 | 337.322 | 7.9 | air |  |
| 16 | -110.854 | 2.05 | 1.80518 / 25.5 | element 10 |
| 17 | 172.807 | 17.46 | air |  |
| 18 | 115.539 | 5.14 | 1.58144 / 40.9 | element 11 |
| 19 | -51.306 | 9.97 | air |  |
| 20 | -24.684 | 2.05 | 1.713 / 53.9 | element 12 |
| 21 | -52.917 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.7 | mm | 0.287 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 58.318 | mm | 0.4302 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 120.941 | mm | 0.484 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 58.318 | mm | 0.725646 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 204 | mm | 0.816 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 58.318 | mm | 1.224 | printed | Embodiment 5 in text.md |
| f_g1 | focal length, surfaces 1 to 5 |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| f_g2 | focal length, surfaces 14 to 21 |  | 114 | mm | 0.456 | printed | lens table of Embodiment 5 in text.md |
| f_g3 | focal length, surfaces 14 to 17 |  | 183.941 | mm | 0.7358 | printed | lens table of Embodiment 5 in text.md |
| f_g4 | focal length, surfaces 18 to 21 |  | 275.568 | mm | 1.1023 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
