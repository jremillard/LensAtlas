# Zoom lens, 14 elements, 11 to 88 mm, f/1.6

- lens: US4437733A/embodiment-3
- source: US4437733A
- example: Third Embodiment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11 to 88
- f_number: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens". It has 14 elements with spherical
surfaces only. The focal length is 11 to 88 mm at f/1.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d10 | d12 | d24 |
|---|---|---|---|---|---|---|
| 1 | 11 | 1.6 | 0.89 | 41.97 | 2.11 | 11.43 |
| 2 | 31 | 1.6 | 25.76 | 13.27 | 5.93 | 11.43 |
| 3 | 88 | 1.6 | 39.85 | 3.26 | 1.86 | 11.43 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.62 | 1.3 | 1.80518 / 25.5 | element 1 |
| 2 | 47 | 10.3 | 1.6516 / 58.5 | element 2 |
| 3 | -401.7 | 0.1 | air |  |
| 4 | 49.64 | 5.4 | 1.5168 / 64.2 | element 3 |
| 5 | 129.551 | d5 | air |  |
| 6 | 89.89 | 1 | 1.713 / 53.9 | element 4 |
| 7 | 15.41 | 5.8 | air |  |
| 8 | -20.4 | 1 | 1.58913 / 61.2 | element 5 |
| 9 | 18.05 | 3.9 | 1.71736 / 29.5 | element 6 |
| 10 | -298.366 | d10 | air |  |
| 11 | -23.88 | 1 | 1.60311 / 60.7 | element 7 |
| 12 | -227.227 | d12 | air |  |
| 13 | -158.642 | 3.2 | 1.713 / 53.9 | element 8 |
| 14 | -29.277 | 0.1 | air |  |
| 15 | 61.016 | 5.9 | 1.58913 / 61.2 | element 9 |
| 16 | -22.4 | 1 | 1.80518 / 25.5 | element 10 |
| 17 | -50.736 | 0.3 | air |  |
| 18 | infinity | 10 | 1.57501 / 41.3 | element 11 |
| 19 | infinity | 4 | air |  |
| 20 | 40.658 | 2.5 | 1.74443 / 49.4 | element 12 |
| 21 | 103.601 | 29.7 | air |  |
| 22 | 16.288 | 1 | 1.7552 / 27.5 | element 13 |
| 23 | 8.967 | 6 | 1.56883 / 56 | element 14 |
| 24 | -1564.799 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11 | mm | 0.246 | printed | Third Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.43 | mm | 0.15 | printed | Third Embodiment in text.md |
| f_2 | focal length | position 2 | 31 | mm | 0.038 | printed | Third Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 11.43 | mm | 0.15 | printed | Third Embodiment in text.md |
| f_3 | focal length | position 3 | 88 | mm | 2.769 | printed | Third Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 11.43 | mm | 0.15 | printed | Third Embodiment in text.md |
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 72.1 | mm | 0.06 | printed | Third Embodiment in text.md |
| fg2 | focal length of group 2, surfaces 6 to 10 |  | -16.4 | mm | 0.06 | printed | Third Embodiment in text.md |
| fg3 | focal length of group 3, surfaces 11 to 12 |  | -44.3 | mm | 0.06 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are nominal: the table gives 11.23, 30.96, 85.36 (printed 11, 31, 88)
  and one image distance at all three positions.
- The plane block of glass is the prism that splits off the light for the finder.
- The table was read by an AI from the text of the patent and traced before it was taken.
