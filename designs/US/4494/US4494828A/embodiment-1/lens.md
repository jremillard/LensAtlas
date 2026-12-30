# Zoom lens, 12 elements, 36 to 97 mm, f/3.6 to 4.6

- lens: US4494828A/embodiment-1
- source: US4494828A
- example: TABLE 1, Embodiment 1 in text.md
- type: zoom lens
- elements: 12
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
zoom ratio ranging to wide angle photography". It has 12 elements with spherical surfaces only. The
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

| position | focal length | F-number | d5 | d13 | d18 | d22 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 0.6 | 18.5 | 10 | 38.73795 |
| 2 | 60 | not given | 7.989 | 9.152 | 8.3 | 49.78221 |
| 3 | 97 | 4.6 | 15.809 | 1.861 | 7.1 | 58.26549 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.361 | 3.5 | 1.6968 / 55.5 | element 1 |
| 2 | 126.727 | 0.1 | air |  |
| 3 | 43.958 | 1.2 | 1.84666 / 23.9 | element 2 |
| 4 | 28.169 | 8.5 | 1.6968 / 55.5 | element 3 |
| 5 | 182.209 | d5 | air |  |
| 6 | 81.163 | 1.3 | 1.67 / 57.1 | element 4 |
| 7 | 14.454 | 5.5 | air |  |
| 8 | -140.019 | 1 | 1.67 / 57.1 | element 5 |
| 9 | 29.775 | 0.1 | air |  |
| 10 | 21.595 | 3.15 | 1.80518 / 25.4 | element 6 |
| 11 | 154.105 | 1.8 | air |  |
| 12 | -33.009 | 1 | 1.67 / 57.1 | element 7 |
| 13 | -186.185 | d13 | air |  |
| 14 | -507.64 | 2.5 | 1.62135 / 61.3 | element 8 |
| 15 | -34.024 | 0.15 | air |  |
| 16 | 17.485 | 6 | 1.51454 / 54.7 | element 9 |
| 17 | -23.105 | 4 | 1.80741 / 31.6 | element 10 |
| 18 | 57.327 | d18 | air |  |
| 19 | 364.87 | 4 | 1.66608 / 47.9 | element 11 |
| 20 | -20.606 | 4 | air |  |
| 21 | -14.158 | 1.5 | 1.8075 / 35.5 | element 12 |
| 22 | -23.398 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 1, Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | TABLE 1, Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | TABLE 1, Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
