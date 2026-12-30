# Zoom lens, 12 elements, 72.094 to 203.999 mm, f/4.6

- lens: US5440430A/embodiment-1
- source: US5440430A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.094 to 203.999
- f_number: 4.6
- half_field_deg: 13.46 to 5.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Five-element telescopic zooming lens". It has 12
elements with spherical surfaces only. The focal length is 72.094 to 203.999 mm at f/4.6, with a
half field of 13.46 to 5.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.0943 | 4.6 | 13.46 | 4.7155 | 36.9907 | 7.1439 | 33.6629 | 39.717322 |
| 2 | 121.3 | 4.6 | not given | 29.402 | 20.8495 | 17.5882 | 27.2187 | 46.161022 |
| 3 | 203.9993 | 4.6 | 5.85 | 58.4414 | 13.9653 | 7.1439 | 5.5349 | 67.843692 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.127 | 2.5 | 1.80458 / 25.5 | element 1 |
| 2 | 66.003 | 5.5 | 1.51823 / 58.9 | element 2 |
| 3 | 339.394 | 0.3 | air |  |
| 4 | 64.596 | 5.5 | 1.5168 / 64.1 | element 3 |
| 5 | 1140.121 | d5 | air |  |
| 6 | -63.967 | 1.8 | 1.6968 / 55.6 | element 4 |
| 7 | 26.175 | 1.5 | air |  |
| 8 | 27.841 | 2.6 | 1.80458 / 25.5 | element 5 |
| 9 | 62.585 | d9 | air |  |
| 10 | 350.611 | 1.8 | 1.7552 / 27.6 | element 6 |
| 11 | 60.534 | 4.5 | 1.5168 / 64.1 | element 7 |
| 12 | -37.733 | d12 | air |  |
| 13 | -27.164 | 2 | 1.7495 / 35.2 | element 8 |
| 14 | -41.483 | 0.1 | air |  |
| 15 | 63.343 | 1.7 | 1.80384 / 33.9 | element 9 |
| 16 | 26.291 | 6 | 1.67003 / 47.1 | element 10 |
| 17 | -53.244 | d17 | air |  |
| 18 | 101.552 | 3 | 1.71736 / 29.5 | element 11 |
| 19 | -74.693 | 1.7 | 1.79668 / 45.4 | element 12 |
| 20 | 39.204 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.0943 | mm | 0.288 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.7191 | mm | 0.159 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 121.3 | mm | 0.485 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.1634 | mm | 0.185 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 203.9993 | mm | 0.816 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.8468 | mm | 0.271 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is between the second and the third lens group, that is in
  front of surface 10. Its distance is not printed.
- Field: the patent prints 26.92 degrees for the full field of position 1. The other two examples
  with the same focal length print 34.7 degrees, so this is most likely a misprint.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
