# Zoom lens, 13 elements, 67 to 194 mm, f/4

- lens: US4504125A/embodiment-1
- source: US4504125A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 67 to 194
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 67 to 194 mm at f/4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d12 | d15 | d23 |
|---|---|---|---|---|---|---|
| 1 | 67 | 4 | 1.282 | 36.535 | 11.431 | 41.143 |
| 2 | 114 | 4 | 23.524 | 23.47 | 2.256 | 41.143 |
| 3 | 194 | 4 | 36.589 | 1.228 | 11.431 | 41.143 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.584 | 2.7 | 1.78472 / 25.68 | element 1 |
| 2 | 56.047 | 7.2 | 1.58913 / 60.97 | element 2 |
| 3 | -3513.726 | 0.15 | air |  |
| 4 | 84.41 | 5 | 1.51633 / 64.15 | element 3 |
| 5 | -2190.332 | d5 | air |  |
| 6 | -186.863 | 1.5 | 1.713 / 53.84 | element 4 |
| 7 | 23.862 | 3.7 | 1.80518 / 25.43 | element 5 |
| 8 | 34.675 | 4 | air |  |
| 9 | -59.071 | 1.45 | 1.7725 / 49.66 | element 6 |
| 10 | 123.217 | 0.64 | air |  |
| 11 | 71.931 | 2.95 | 1.80518 / 25.43 | element 7 |
| 12 | -7730.28 | d12 | air |  |
| 13 | 116.711 | 5.84 | 1.51633 / 64.15 | element 8 |
| 14 | -31.816 | 2.2 | 1.78472 / 25.68 | element 9 |
| 15 | -54.816 | d15 | air |  |
| 16 | 34.489 | 4.62 | 1.62012 / 49.66 | element 10 |
| 17 | -2770.959 | 1.88 | air |  |
| 18 | -229.365 | 1.92 | 1.76182 / 26.52 | element 11 |
| 19 | 191.998 | 45.653 | air |  |
| 20 | -18.906 | 1.92 | 1.7725 / 49.66 | element 12 |
| 21 | -41.177 | 0.15 | air |  |
| 22 | 155.437 | 4.6 | 1.53172 / 48.9 | element 13 |
| 23 | -48.663 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 67 | mm | 0.268 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.143 | mm | 0.05 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 114 | mm | 0.456 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 41.143 | mm | 0.05 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 41.143 | mm | 0.05 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives no place for the stop, only that it moves together with the third group. Surface
  13, the front of that group, is used here.
- Misprint corrected: the radius of surface 5 is printed as -2910.332, in the claim as well. Used
  here: -2190.332. With it the first group has exactly the printed focal length 96.453, the three
  focal lengths fit and the image stays in place; with the printed number the longest focal length
  is 1.3 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
