# Zoom lens, 12 elements, 71.5 to 205 mm, f/4.1 to 5.5

- lens: US4840469A/embodiment-5
- source: US4840469A
- example: Fifth Embodiment in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.5 to 205
- f_number: 4.1 to 5.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Telephoto zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 71.5 to 205 mm at f/4.1 to 5.5. The table gives 3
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
| 1 | 71.5 | 4.1 | 1.586 | 17.3 | 42.725 |
| 2 | 115 | not given | 25.921 | 11.136 | 47.511 |
| 3 | 205 | 5.5 | 37.783 | 1.853 | 70.89 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.31 | 2.3 | 1.80458 / 25.5 | element 1 |
| 2 | 63.79 | 6 | 1.5168 / 64.1 | element 2 |
| 3 | 1325.679 | 0.1 | air |  |
| 4 | 95.278 | 5.4 | 1.5168 / 64.1 | element 3 |
| 5 | -298.179 | d5 | air |  |
| 6 | -155.511 | 1.2 | 1.6516 / 58.5 | element 4 |
| 7 | 20.55 | 3.4 | 1.86074 / 23 | element 5 |
| 8 | 36.637 | 4.2 | air |  |
| 9 | -34.912 | 1.2 | 1.6516 / 58.5 | element 6 |
| 10 | 2426.367 | d10 | air |  |
| 11 | 115.89 | 3.5 | 1.5186 / 70.1 | element 7 |
| 12 | -84.561 | 0.2 | air |  |
| 13 | 50.935 | 4.3 | 1.48749 / 70.2 | element 8 |
| 14 | -88.68 | 0.8 | air |  |
| 15 | 38.863 | 5.2 | 1.5168 / 64.1 | element 9 |
| 16 | -54.825 | 1.4 | 1.7847 / 26.1 | element 10 |
| 17 | 145.469 | 39.8 | air |  |
| 18 | -19.312 | 2.1 | 1.77279 / 49.4 | element 11 |
| 19 | -32.084 | 0.2 | air |  |
| 20 | -701.705 | 2.8 | 1.74077 / 27.6 | element 12 |
| 21 | -64.629 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.5 | mm | 0.286 | printed | Fifth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 42.725 | mm | 0.429 | printed | Fifth Embodiment in text.md |
| f_2 | focal length | position 2 | 115 | mm | 0.46 | printed | Fifth Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 47.511 | mm | 0.69 | printed | Fifth Embodiment in text.md |
| f_3 | focal length | position 3 | 205 | mm | 0.82 | printed | Fifth Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 70.89 | mm | 1.23 | printed | Fifth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop between the front and rear parts of the third group, in the space behind
  surface 17; its exact place is not printed. Surface 18, the front of the rear part, is used here.
- The radius of surface 5 is printed as -289.179. Two digits are exchanged: with -298.179 all three
  focal lengths and image distances follow to 0.01 mm; as printed the long end has 202.4 instead of
  205 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
