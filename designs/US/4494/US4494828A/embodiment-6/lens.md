# Zoom lens, 13 elements, 36 to 97 mm, f/3.6 to 4.6

- lens: US4494828A/embodiment-6
- source: US4494828A
- example: TABLE 6, Embodiment 6 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 97
- f_number: 3.6 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system of relatively high
zoom ratio ranging to wide angle photography". It has 13 elements with spherical surfaces only. The
focal length is 36 to 97 mm at f/3.6 to 4.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d14 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 0.8 | 20.35 | 10.761 | 34.47294 |
| 2 | 60 | not given | 6.88 | 9.796 | 9.061 | 46.72492 |
| 3 | 97 | 4.6 | 14.837 | 2 | 7.961 | 55.61954 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.111 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 44.444 | 7.5 | 1.6968 / 55.5 | element 2 |
| 3 | 302.938 | 0.1 | air |  |
| 4 | 43.716 | 4.7 | 1.6968 / 55.5 | element 3 |
| 5 | 179.572 | d5 | air |  |
| 6 | 116.172 | 2.5 | 1.80518 / 25.4 | element 4 |
| 7 | -181.818 | 1.3 | 1.744 / 44.9 | element 5 |
| 8 | 16.378 | 6 | air |  |
| 9 | -210.939 | 1 | 1.6968 / 55.5 | element 6 |
| 10 | 38.27 | 0.1 | air |  |
| 11 | 24.705 | 3.8 | 1.80518 / 25.4 | element 7 |
| 12 | 168.276 | 2 | air |  |
| 13 | -34 | 1 | 1.6968 / 55.5 | element 8 |
| 14 | -140.06 | d14 | air |  |
| 15 | 1453.91 | 2.5 | 1.62135 / 61.3 | element 9 |
| 16 | -35.438 | 0.1 | air |  |
| 17 | 17.778 | 6.5 | 1.51602 / 56.8 | element 10 |
| 18 | -23.168 | 2 | 1.80741 / 31.6 | element 11 |
| 19 | 57.326 | d19 | air |  |
| 20 | 2753.303 | 4 | 1.7106 / 43.3 | element 12 |
| 21 | -23.278 | 5.8 | air |  |
| 22 | -14.394 | 1.5 | 1.8075 / 35.5 | element 13 |
| 23 | -25.06 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 6, Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | TABLE 6, Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | TABLE 6, Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
