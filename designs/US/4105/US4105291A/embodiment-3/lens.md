# Zoom lens, 13 elements, 8.51186 to 24.22375 mm, f/1

- lens: US4105291A/embodiment-3
- source: US4105291A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.51186 to 24.22375
- f_number: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Large aperture zoom lens". It has 13 elements
with spherical surfaces only. The focal length is 8.51186 to 24.22375 mm at f/1. The table gives 3
positions.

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
| 1 | 8.51186 | 1.235 | 17.567 | 12.7 | 7.91021 |
| 2 | 14.34 | 11.504 | 11.485 | 8.513 | 7.907649 |
| 3 | 24.22375 | 17.608 | 1.194 | 12.7 | 7.902436 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.615 | 1.5 | 1.7552 / 27.5 | element 1 |
| 2 | 41.239 | 8.09 | 1.5891 / 61.1 | element 2 |
| 3 | -105.227 | 0.15 | air |  |
| 4 | 31.72 | 4.9 | 1.5891 / 61.1 | element 3 |
| 5 | 103.332 | d5 | air |  |
| 6 | -1685.956 | 0.9 | 1.5891 / 61.1 | element 4 |
| 7 | 14.518 | 3.69 | air |  |
| 8 | -27.172 | 0.9 | 1.5891 / 61.1 | element 5 |
| 9 | 17.613 | 2.64 | 1.8051 / 25.4 | element 6 |
| 10 | 65.988 | d10 | air |  |
| 11 | 32.001 | 2.68 | 1.5891 / 61.1 | element 7 |
| 12 | -163.107 | d12 | air |  |
| 13 | infinity | 3.5 | air | stop |
| 14 | 29.092 | 2.21 | 1.7725 / 49.7 | element 8 |
| 15 | 1637.39 | 0.1 | air |  |
| 16 | 24.093 | 2.4 | 1.7725 / 49.7 | element 9 |
| 17 | -128.013 | 0.83 | air |  |
| 18 | -19.883 | 5.02 | 1.8051 / 25.4 | element 10 |
| 19 | 13.981 | 5.03 | air |  |
| 20 | 51.316 | 4.4 | 1.7725 / 49.7 | element 11 |
| 21 | -15.99 | 0.06 | air |  |
| 22 | 14.198 | 4.79 | 1.7725 / 49.7 | element 12 |
| 23 | -27.792 | 0.6 | 1.8051 / 25.4 | element 13 |
| 24 | 51.29 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.51186 | mm | 0.034 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 14.34 | mm | 0.0574 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 24.22375 | mm | 0.0969 | printed | Embodiment 3 in text.md |
| f_a | focal length of the first group | surfaces 1 to 5 | 48.16 | mm | 0.144 | printed | text.md, below the table |
| f_b | focal length of the second group | surfaces 6 to 10 | -14.96 | mm | 0.045 | printed | text.md, below the table |
| f_c | focal length of the third group | surfaces 11 to 12 | 45.61 | mm | 0.137 | printed | text.md, below the table |
| f_d | focal length of the fourth group | surfaces 14 to 24 | 13.6 | mm | 0.041 | printed | text.md, below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index and Abbe number are printed one line below the space they belong to; put back by one
  line the lens has the printed focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
