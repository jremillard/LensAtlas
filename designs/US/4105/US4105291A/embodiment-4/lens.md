# Zoom lens, 13 elements, 8.71539 to 20.69907 mm, f/0.98

- lens: US4105291A/embodiment-4
- source: US4105291A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.71539 to 20.69907
- f_number: 0.98
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Large aperture zoom lens". It has 13 elements
with spherical surfaces only. The focal length is 8.71539 to 20.69907 mm at f/0.98. The table gives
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
| 1 | 8.71539 | 1.442 | 12.079 | 8.8 | 7.365904 |
| 2 | 13.431 | 7.919 | 7.876 | 6.525 | 7.36658 |
| 3 | 20.69907 | 12.122 | 1.398 | 8.8 | 7.368338 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.596 | 1.75 | 1.8051 / 25.4 | element 1 |
| 2 | 36.499 | 7.23 | 1.5891 / 61.1 | element 2 |
| 3 | -89.454 | 0.15 | air |  |
| 4 | 25.412 | 4.79 | 1.5891 / 61.1 | element 3 |
| 5 | 100.536 | d5 | air |  |
| 6 | -165.989 | 0.9 | 1.5891 / 61.1 | element 4 |
| 7 | 11.234 | 3.36 | air |  |
| 8 | -19.499 | 0.9 | 1.5163 / 64.1 | element 5 |
| 9 | 13.673 | 2.6 | 1.8051 / 25.4 | element 6 |
| 10 | 48.356 | d10 | air |  |
| 11 | 32.86 | 2.81 | 1.5891 / 61.1 | element 7 |
| 12 | -59.851 | d12 | air |  |
| 13 | infinity | 2.5 | air | stop |
| 14 | 31.921 | 2.2 | 1.7725 / 49.7 | element 8 |
| 15 | -456.437 | 0.1 | air |  |
| 16 | 22.437 | 2.52 | 1.7725 / 49.7 | element 9 |
| 17 | -97.462 | 0.84 | air |  |
| 18 | -17.034 | 4.61 | 1.8051 / 25.4 | element 10 |
| 19 | 13.541 | 3.7 | air |  |
| 20 | 45.087 | 5.81 | 1.7725 / 49.7 | element 11 |
| 21 | -14.299 | 0.1 | air |  |
| 22 | 13.193 | 4.59 | 1.7725 / 49.7 | element 12 |
| 23 | -24.712 | 0.6 | 1.8051 / 25.4 | element 13 |
| 24 | 38.649 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.71539 | mm | 0.0349 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 13.431 | mm | 0.0537 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 20.69907 | mm | 0.0828 | printed | Embodiment 4 in text.md |
| f_a | focal length of the first group | surfaces 1 to 5 | 37.91 | mm | 0.114 | printed | text.md, below the table |
| f_b | focal length of the second group | surfaces 6 to 10 | -11.97 | mm | 0.036 | printed | text.md, below the table |
| f_c | focal length of the third group | surfaces 11 to 12 | 36.41 | mm | 0.109 | printed | text.md, below the table |
| f_d | focal length of the fourth group | surfaces 14 to 24 | 12.9 | mm | 0.039 | printed | text.md, below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index and Abbe number are printed one line below the space they belong to; put back by one
  line the lens has the printed focal lengths.
- The last space before the diaphragm is printed as 8.000 at the short focal length. Used: 8.800, as
  at the long end; only then the three moving spaces add up to the same length (22.32) at all
  positions. The light is nearly parallel there, so the focal length hardly depends on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
