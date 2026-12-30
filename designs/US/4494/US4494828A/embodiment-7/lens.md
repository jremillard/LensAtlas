# Zoom lens, 13 elements, 36 to 82.5 mm, f/3.6

- lens: US4494828A/embodiment-7
- source: US4494828A
- example: TABLE 7, Embodiment 7 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 82.5
- f_number: 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system of relatively high
zoom ratio ranging to wide angle photography". It has 13 elements with spherical surfaces only. The
focal length is 36 to 82.5 mm at f/3.6. The table gives 3 positions.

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

| position | focal length | F-number | d5 | d13 | d15 | d24 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 0.7 | 18 | 2 | 37.60248 |
| 2 | 50 | 3.6 | 8.145 | 7.752 | 4.803 | 37.60306 |
| 3 | 82.5 | 3.6 | 17.142 | 1 | 2.557 | 37.60685 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 41.667 | 11 | 1.6968 / 55.5 | element 2 |
| 3 | 342.079 | 0.1 | air |  |
| 4 | 39.404 | 7 | 1.6968 / 55.5 | element 3 |
| 5 | 154.373 | d5 | air |  |
| 6 | 74.521 | 1.3 | 1.6583 / 58.4 | element 4 |
| 7 | 14.139 | 6.444 | air |  |
| 8 | -165.046 | 1.2 | 1.66608 / 47.9 | element 5 |
| 9 | 32.188 | 0.1 | air |  |
| 10 | 21.488 | 3.5 | 1.80518 / 25.4 | element 6 |
| 11 | 238.282 | 2 | air |  |
| 12 | -33.43 | 1.2 | 1.6583 / 58.5 | element 7 |
| 13 | 2734.481 | d13 | air |  |
| 14 | -69.231 | 1.2 | 1.6783 / 49 | element 8 |
| 15 | -618.085 | d15 | air |  |
| 16 | 246.731 | 2.5 | 1.6172 / 54 | element 9 |
| 17 | -30.782 | 0.1 | air |  |
| 18 | 17.982 | 6 | 1.51602 / 56.8 | element 10 |
| 19 | -21.252 | 2 | 1.8075 / 35.5 | element 11 |
| 20 | 65.361 | 8.5 | air |  |
| 21 | 220.819 | 4 | 1.6783 / 49 | element 12 |
| 22 | -22.561 | 5.5 | air |  |
| 23 | -14.3 | 2 | 1.80518 / 25.4 | element 13 |
| 24 | -23.891 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | TABLE 7, Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE 7, Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | TABLE 7, Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text runs the numbers of a table cell together and does not say which space holds which glass.
  The glasses were put in the printed order into the only places that give the printed focal lengths
  at all positions.
- Misprint corrected: the shortest focal length is printed as 26.0. The table gives 36.0; the other
  two agree with the print to 0.01 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
