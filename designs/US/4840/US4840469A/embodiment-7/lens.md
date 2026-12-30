# Zoom lens, 12 elements, 72.818 to 205.565 mm, f/4.5 to 5

- lens: US4840469A/embodiment-7
- source: US4840469A
- example: Seventh Embodiment in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.818 to 205.565
- f_number: 4.5 to 5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Telephoto zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 72.818 to 205.565 mm at f/4.5 to 5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d10 | d21 |
|---|---|---|---|---|---|
| 1 | 72.818 | 4.5 | 0.939 | 20.091 | 42.052 |
| 2 | 133.831 | not given | 25.106 | 10.046 | 49.813 |
| 3 | 205.565 | 5 | 32.939 | 1.65 | 64.511 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.2 | 3.85 | 1.5168 / 64.1 | element 1 |
| 2 | -1450.001 | 0.2 | air |  |
| 3 | 79.42 | 1.95 | 1.80518 / 25.4 | element 2 |
| 4 | 47.81 | 6.3 | 1.5168 / 64.1 | element 3 |
| 5 | -1449.991 | d5 | air |  |
| 6 | -203.083 | 1 | 1.6968 / 55.6 | element 4 |
| 7 | 20.547 | 3.86 | 1.86074 / 23 | element 5 |
| 8 | 37.163 | 3.2 | air |  |
| 9 | -38.171 | 1 | 1.6968 / 55.6 | element 6 |
| 10 | -497.113 | d10 | air |  |
| 11 | 85.72 | 4.55 | 1.61272 / 58.6 | element 7 |
| 12 | -31.16 | 1 | 1.71736 / 29.5 | element 8 |
| 13 | -54.35 | 0.2 | air |  |
| 14 | 27.615 | 5.16 | 1.48749 / 70.2 | element 9 |
| 15 | -88 | 2.94 | air |  |
| 16 | -55 | 2 | 1.7552 / 27.6 | element 10 |
| 17 | infinity | 36.1 | air |  |
| 18 | -17.3 | 1.27 | 1.6968 / 55.6 | element 11 |
| 19 | -30.5 | 0.2 | air |  |
| 20 | 700 | 2.48 | 1.71736 / 29.5 | element 12 |
| 21 | -68.001 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.818 | mm | 0.291 | printed | Seventh Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 42.052 | mm | 0.436908 | printed | Seventh Embodiment in text.md |
| f_2 | focal length | position 2 | 133.831 | mm | 0.535 | printed | Seventh Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 49.813 | mm | 0.802986 | printed | Seventh Embodiment in text.md |
| f_3 | focal length | position 3 | 205.565 | mm | 0.822 | printed | Seventh Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 64.511 | mm | 1.23339 | printed | Seventh Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the front and rear parts of the third group, in the space behind
  surface 17; its exact place is not printed. Surface 18, the front of the rear part, is used here.
- The heading gives 72.318 as the shortest focal length, the zoom table 72.818. The calculation
  confirms 72.818.
- The table was read by an AI from the text of the patent and traced before it was taken.
