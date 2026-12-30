# Zoom lens, 13 elements, 8.71863 to 24.81217 mm, f/0.979

- lens: US4105291A/embodiment-1
- source: US4105291A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.71863 to 24.81217
- f_number: 0.979
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Large aperture zoom lens". It has 13 elements
with spherical surfaces only. The focal length is 8.71863 to 24.81217 mm at f/0.979. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d24 |
|---|---|---|---|---|---|
| 1 | 8.71863 | 1.296 | 14.343 | 9.9 | 7.949547 |
| 2 | 14.67 | 9.511 | 9.478 | 6.55 | 7.949693 |
| 3 | 24.81217 | 14.394 | 1.245 | 9.9 | 7.951997 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.031 | 2 | 1.8051 / 25.4 | element 1 |
| 2 | 37.259 | 7.52 | 1.5891 / 61.1 | element 2 |
| 3 | -76.41 | 0.12 | air |  |
| 4 | 25.085 | 4.51 | 1.6229 / 58.2 | element 3 |
| 5 | 67.908 | d5 | air |  |
| 6 | -953.365 | 0.9 | 1.5891 / 61.1 | element 4 |
| 7 | 11.473 | 3.2 | air |  |
| 8 | -19.418 | 0.72 | 1.5891 / 61.1 | element 5 |
| 9 | 14.172 | 2.69 | 1.8051 / 25.4 | element 6 |
| 10 | 72.777 | d10 | air |  |
| 11 | 27.542 | 2.68 | 1.5891 / 61.1 | element 7 |
| 12 | -107.516 | d12 | air |  |
| 13 | infinity | 2.5 | air | stop |
| 14 | 33.893 | 2.24 | 1.7725 / 49.7 | element 8 |
| 15 | -8678.084 | 0.1 | air |  |
| 16 | 21.228 | 2.65 | 1.7725 / 49.7 | element 9 |
| 17 | -317.316 | 1.13 | air |  |
| 18 | -17.769 | 5.03 | 1.8051 / 25.4 | element 10 |
| 19 | 17.058 | 3.86 | air |  |
| 20 | 84.743 | 5.22 | 1.7725 / 49.7 | element 11 |
| 21 | -15.369 | 0.07 | air |  |
| 22 | 14.317 | 4.68 | 1.7725 / 49.7 | element 12 |
| 23 | -21.145 | 0.6 | 1.8051 / 25.4 | element 13 |
| 24 | 67.665 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.71863 | mm | 0.0349 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 14.67 | mm | 0.0587 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 24.81217 | mm | 0.0992 | printed | Embodiment 1 in text.md |
| f_a | focal length of the first group | surfaces 1 to 5 | 39.52 | mm | 0.119 | printed | text.md, below the table |
| f_b | focal length of the second group | surfaces 6 to 10 | -11.97 | mm | 0.036 | printed | text.md, below the table |
| f_c | focal length of the third group | surfaces 11 to 12 | 37.49 | mm | 0.112 | printed | text.md, below the table |
| f_d | focal length of the fourth group | surfaces 14 to 24 | 13.95 | mm | 0.042 | printed | text.md, below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index and Abbe number are printed one line below the space they belong to; put back by one
  line the lens has the printed focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
