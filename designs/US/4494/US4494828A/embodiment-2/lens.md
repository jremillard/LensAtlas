# Zoom lens, 13 elements, 36 to 97 mm, f/3.6 to 4.6

- lens: US4494828A/embodiment-2
- source: US4494828A
- example: TABLE 2, Embodiment 2 in text.md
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

| position | focal length | F-number | d5 | d15 | d20 | d24 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 0.6 | 18 | 10 | 37.26966 |
| 2 | 60 | not given | 9.261 | 9.479 | 8.3 | 47.49023 |
| 3 | 97 | 4.6 | 17.393 | 2.401 | 7.1 | 55.76603 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 41.322 | 7.5 | 1.6968 / 55.5 | element 2 |
| 3 | 250.3 | 0.1 | air |  |
| 4 | 43.852 | 4.5 | 1.6968 / 55.5 | element 3 |
| 5 | 176.326 | d5 | air |  |
| 6 | 67.412 | 1.3 | 1.67 / 57.1 | element 4 |
| 7 | 14.963 | 5.9 | air |  |
| 8 | -231.857 | 1 | 1.67 / 57.1 | element 5 |
| 9 | 31.696 | 0.1 | air |  |
| 10 | 21.783 | 3.3 | 1.80518 / 25.4 | element 6 |
| 11 | 214.482 | 1.923 | air |  |
| 12 | -34.066 | 1 | 1.67 / 57.1 | element 7 |
| 13 | 83.105 | 0.1 | air |  |
| 14 | 60.002 | 2 | 1.744 / 44.9 | element 8 |
| 15 | 93.246 | d15 | air |  |
| 16 | -812.018 | 2.5 | 1.62135 / 61.3 | element 9 |
| 17 | -32.614 | 0.15 | air |  |
| 18 | 17.818 | 6 | 1.50137 / 56.4 | element 10 |
| 19 | -23.326 | 4 | 1.80741 / 31.6 | element 11 |
| 20 | 63.062 | d20 | air |  |
| 21 | 356.557 | 4 | 1.6783 / 49 | element 12 |
| 22 | -23.366 | 5.8 | air |  |
| 23 | -14.626 | 1.5 | 1.8075 / 35.5 | element 13 |
| 24 | -23.999 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 2, Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | TABLE 2, Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | TABLE 2, Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
