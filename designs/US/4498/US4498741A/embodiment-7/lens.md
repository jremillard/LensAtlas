# Zoom lens, 18 elements, 36.037 to 103.028 mm, f/3.5 to 4

- lens: US4498741A/embodiment-7
- source: US4498741A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.037 to 103.028
- f_number: 3.5 to 4
- half_field_deg: 31.542 to 11.358
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konishiroku Photo Industry Co., Ltd. from the patent "Compact, wide
magnification-variable zoom lens system". It has 18 elements with spherical surfaces only. The focal
length is 36.037 to 103.028 mm at f/3.5 to 4, with a half field of 31.542 to 11.358 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.037 | 3.5 | 31.542 | 2 | 28.94 | 1.99 | 9.01 | 54.997 |
| 2 | 57.524 | 3.8 | not given | 18.36 | 16.816 | 5 | 6 | 58.007 |
| 3 | 103.028 | 4 | 11.358 | 35.5 | 3.986 | 9 | 2 | 62.007 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.178 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 55.258 | 6.8 | 1.62299 / 58.2 | element 2 |
| 3 | 626.009 | 0.2 | air |  |
| 4 | 77.22 | 5.3 | 1.62299 / 58.2 | element 3 |
| 5 | 138.991 | d5 | air |  |
| 6 | 130.208 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 22.668 | 6.55 | air |  |
| 8 | -91.004 | 2.8 | 1.80518 / 25.4 | element 5 |
| 9 | -48.131 | 1.2 | 1.7725 / 49.6 | element 6 |
| 10 | 173.421 | 0.2 | air |  |
| 11 | 38.169 | 3 | 1.80518 / 25.4 | element 7 |
| 12 | 61.321 | d12 | air |  |
| 13 | 70.33 | 3.8 | 1.62299 / 58.2 | element 8 |
| 14 | -36.916 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | -52.865 | 0.2 | air |  |
| 16 | 29.748 | 3.5 | 1.62299 / 58.2 | element 10 |
| 17 | 81.902 | d17 | air |  |
| 18 | 149.3 | 3 | 1.71736 / 29.5 | element 11 |
| 19 | -34.917 | 1.2 | 1.713 / 53.8 | element 12 |
| 20 | 59.961 | 1.5 | air |  |
| 21 | -32.764 | 1 | 1.713 / 53.8 | element 13 |
| 22 | 113.669 | d22 | air |  |
| 23 | -63.315 | 5.5 | 1.713 / 53.8 | element 14 |
| 24 | -16.032 | 1 | 1.80518 / 25.4 | element 15 |
| 25 | -26 | 0.2 | air |  |
| 26 | -365.9 | 1 | 1.8061 / 40.9 | element 16 |
| 27 | 26.112 | 7.5 | 1.62299 / 58.2 | element 17 |
| 28 | -60.828 | 0.2 | air |  |
| 29 | 41.996 | 7 | 1.62299 / 58.2 | element 18 |
| 30 | 94.554 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.037 | mm | 0.144 | printed | Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 54.997 | mm | 0.216222 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 57.524 | mm | 0.23 | printed | Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 58.007 | mm | 0.345144 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 103.028 | mm | 0.412 | printed | Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 62.007 | mm | 0.618168 | printed | Embodiment 7 in text.md |
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 122.66 | mm | 0.02 | printed | Embodiment 7 in text.md |
| fg2 | focal length of group 2, surfaces 6 to 12 |  | -29.892 | mm | 0.02 | printed | Embodiment 7 in text.md |
| fg3 | focal length of group 3, surfaces 13 to 17 |  | 30.741 | mm | 0.02 | printed | Embodiment 7 in text.md |
| fg5 | focal length of group 5, surfaces 23 to 30 |  | 39.804 | mm | 0.02 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 28 is printed as -60.838 in the description and as -60.828 in claim 17. Used
  here: -60.828. With it the focal lengths are 36.038, 57.527 and 103.033 and the image distances
  55.000, 58.010 and 62.010, closer to the printed ones than with -60.838 (36.042, 57.533, 103.045).
- The five groups move separately in general. The third and the fifth group move together, and the
  fourth group stands still.
- The index of the glass behind surface 9 is printed as 177.250: 1.77250.
- The table was read by an AI from the text of the patent and traced before it was taken.
