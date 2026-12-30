# Zoom lens, 13 elements, 36 to 97 mm, f/3.6 to 4.6

- lens: US4494828A/embodiment-5
- source: US4494828A
- example: TABLE 5, Embodiment 5 in text.md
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
| 1 | 36 | 3.6 | 0.8 | 20.876 | 11 | 35.98086 |
| 2 | 60 | not given | 7.086 | 10.027 | 9.3 | 48.5294 |
| 3 | 97 | 4.6 | 15.253 | 2 | 8.2 | 57.65615 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.111 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 43.478 | 7.5 | 1.6968 / 55.5 | element 2 |
| 3 | 295.194 | 0.1 | air |  |
| 4 | 43.521 | 4.5 | 1.6968 / 55.5 | element 3 |
| 5 | 182.083 | d5 | air |  |
| 6 | 92.924 | 1.3 | 1.744 / 44.9 | element 4 |
| 7 | 16.759 | 6 | air |  |
| 8 | -192.374 | 1 | 1.6968 / 55.5 | element 5 |
| 9 | 37.024 | 0.1 | air |  |
| 10 | 24.946 | 3.8 | 1.80518 / 25.4 | element 6 |
| 11 | -100 | 1 | 1.66755 / 42 | element 7 |
| 12 | 154.409 | 2 | air |  |
| 13 | -34.832 | 1 | 1.6968 / 55.5 | element 8 |
| 14 | -173.81 | d14 | air |  |
| 15 | 28818.416 | 2.5 | 1.62135 / 61.3 | element 9 |
| 16 | -36.755 | 0.1 | air |  |
| 17 | 17.914 | 6.5 | 1.52133 / 51.1 | element 10 |
| 18 | -23.483 | 2 | 1.80741 / 31.6 | element 11 |
| 19 | 57.02 | d19 | air |  |
| 20 | 906.535 | 4 | 1.6779 / 55.4 | element 12 |
| 21 | -23.143 | 5.8 | air |  |
| 22 | -14.444 | 1.5 | 1.8075 / 35.5 | element 13 |
| 23 | -24.692 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 5, Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | TABLE 5, Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | TABLE 5, Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
