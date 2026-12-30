# Zoom lens, 13 elements, 36 to 97 mm, f/3.6 to 4.6

- lens: US4494828A/embodiment-3
- source: US4494828A
- example: TABLE 3, Embodiment 3 in text.md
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
| 1 | 36 | 3.6 | 0.6 | 17.5 | 10 | 35.40626 |
| 2 | 60 | not given | 8.8 | 8.869 | 8.3 | 45.74145 |
| 3 | 97 | 4.6 | 16.809 | 1.804 | 7.1 | 54.00293 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 41.322 | 7.5 | 1.6968 / 55.5 | element 2 |
| 3 | 222.539 | 0.1 | air |  |
| 4 | 41.621 | 4.7 | 1.6968 / 55.5 | element 3 |
| 5 | 154.849 | d5 | air |  |
| 6 | 72.743 | 1.3 | 1.67 / 57.1 | element 4 |
| 7 | 15.934 | 6 | air |  |
| 8 | -171.978 | 2 | 1.744 / 44.9 | element 5 |
| 9 | -65.535 | 0.5 | air |  |
| 10 | -74.147 | 1 | 1.67 / 57.1 | element 6 |
| 11 | 29.596 | 0.1 | air |  |
| 12 | 22.219 | 3.3 | 1.80518 / 25.4 | element 7 |
| 13 | 202.91 | 1.742 | air |  |
| 14 | -34.299 | 1 | 1.67 / 57.1 | element 8 |
| 15 | 179.762 | d15 | air |  |
| 16 | -812.018 | 2.5 | 1.62135 / 61.3 | element 9 |
| 17 | -31.143 | 0.15 | air |  |
| 18 | 17.895 | 6 | 1.50137 / 56.4 | element 10 |
| 19 | -23.486 | 4 | 1.80741 / 31.6 | element 11 |
| 20 | 63.062 | d20 | air |  |
| 21 | 334.84 | 4 | 1.671 / 51.8 | element 12 |
| 22 | -23.429 | 5.8 | air |  |
| 23 | -14.642 | 1.5 | 1.8075 / 35.5 | element 13 |
| 24 | -23.898 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 3, Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | TABLE 3, Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | TABLE 3, Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
