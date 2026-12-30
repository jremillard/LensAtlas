# Projection zoom lens, 9 elements, 22.3 to 26.7 mm, f/2.75 to 3

- lens: US7075729B2/embodiment-1
- source: US7075729B2
- example: Embodiment, tables 1 and 2 in text.md
- type: projection zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 22.3 to 26.7
- f_number: 2.75 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Coretronic Corporation from the patent "Zooming lens". It has 9 elements
with spherical surfaces only. The focal length is 22.3 to 26.7 mm at f/2.75 to 3. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d8 | d17 | d20 |
|---|---|---|---|---|---|
| 1 | 22.3 | 2.75 | 18.413 | 34.728 | 0.483 |
| 2 | 26.7 | 3 | 10.287 | 39.622 | 0.483 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.787 | 4.14 | 1.56 / 60.7 | element 1 |
| 2 | 700.757 | 0.143 | air |  |
| 3 | 55.574 | 8.204 | 1.59 / 61.1 | element 2 |
| 4 | 20.466 | 4.914 | air |  |
| 5 | 94.482 | 2.394 | 1.71 / 53.9 | element 3 |
| 6 | 20.247 | 15.017 | air |  |
| 7 | 19.107 | 2.033 | 1.8 / 39.6 | element 4 |
| 8 | 19.996 | d8 | air |  |
| 9 | 40.252 | 3.065 | 1.6 / 65.4 | element 5 |
| 10 | -88.087 | 13.237 | air |  |
| 11 | -15.994 | 1.978 | 1.6 / 38 | element 6 |
| 12 | -21.996 | 6.932 | air |  |
| 13 | -112.917 | 2.553 | 1.64 / 60.1 | element 7 |
| 14 | -25.513 | 4.615 | air |  |
| 15 | 75.213 | 4.879 | 1.54 / 47.2 | element 8 |
| 16 | -18.746 | 1.139 | 1.81 / 25.4 | element 9 |
| 17 | -63.977 | d17 | air |  |
| 18 | infinity | 3 | 1.49 / 70.4 | plate |
| 19 | infinity | 0.483 | air |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.3 | mm | 0.0892 | printed | Embodiment, tables 1 and 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.483 | mm | 0.1338 | printed | Embodiment, tables 1 and 2 in text.md |
| f_2 | focal length | position 2 | 26.7 | mm | 0.107 | printed | Embodiment, tables 1 and 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.483 | mm | 0.1602 | printed | Embodiment, tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
