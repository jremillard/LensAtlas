# Zoom lens, 12 elements, 71.5 to 204.999 mm, f/4.1 to 5.5

- lens: US4840469A/embodiment-4
- source: US4840469A
- example: Fourth Embodiment in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.5 to 204.999
- f_number: 4.1 to 5.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Telephoto zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 71.5 to 204.999 mm at f/4.1 to 5.5. The table gives 3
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
| 1 | 71.5 | 4.1 | 2.25 | 19.898 | 41.337 |
| 2 | 135 | not given | 22.806 | 8.849 | 53.103 |
| 3 | 204.999 | 5.5 | 29.375 | 0.957 | 69.563 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.438 | 3.5 | 1.4645 / 65.8 | element 1 |
| 2 | 802.616 | 0.1 | air |  |
| 3 | 76.116 | 2 | 1.80458 / 25.5 | element 2 |
| 4 | 44.695 | 7.3 | 1.51835 / 60.3 | element 3 |
| 5 | -279.389 | d5 | air |  |
| 6 | -128.684 | 1.2 | 1.6516 / 58.5 | element 4 |
| 7 | 20.994 | 3.2 | 1.86074 / 23 | element 5 |
| 8 | 37.184 | 4.1 | air |  |
| 9 | -37.845 | 1.2 | 1.6516 / 58.5 | element 6 |
| 10 | 6107.025 | d10 | air |  |
| 11 | 119.16 | 4.3 | 1.50137 / 56.5 | element 7 |
| 12 | -37.088 | 0.2 | air |  |
| 13 | 71.445 | 5.3 | 1.5186 / 70.1 | element 8 |
| 14 | -29.228 | 1.4 | 1.7552 / 27.6 | element 9 |
| 15 | -333.136 | 0.8 | air |  |
| 16 | 22.903 | 3.6 | 1.54814 / 45.9 | element 10 |
| 17 | 38.213 | 34.8 | air |  |
| 18 | -15.897 | 2.1 | 1.77279 / 49.4 | element 11 |
| 19 | -24.699 | 0.2 | air |  |
| 20 | -306.837 | 2.8 | 1.86074 / 23 | element 12 |
| 21 | -82.419 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.5 | mm | 0.286 | printed | Fourth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.337 | mm | 0.429 | printed | Fourth Embodiment in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | Fourth Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 53.103 | mm | 0.81 | printed | Fourth Embodiment in text.md |
| f_3 | focal length | position 3 | 204.999 | mm | 0.82 | printed | Fourth Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 69.563 | mm | 1.229994 | printed | Fourth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the front and rear parts of the third group, in the space behind
  surface 17; its exact place is not printed. Surface 18, the front of the rear part, is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
