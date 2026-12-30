# Zoom lens, 13 elements, 8.70759 to 24.81663 mm, f/1.006

- lens: US4105291A/embodiment-2
- source: US4105291A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.70759 to 24.81663
- f_number: 1.006
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Large aperture zoom lens". It has 13 elements
with spherical surfaces only. The focal length is 8.70759 to 24.81663 mm at f/1.006. The table gives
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

| position | focal length | d5 | d10 | d12 | d25 |
|---|---|---|---|---|---|
| 1 | 8.70759 | 1.791 | 15.056 | 10.134 | 7.881753 |
| 2 | 14.697 | 10.462 | 9.92 | 6.5 | 7.881805 |
| 3 | 24.81663 | 15.599 | 1.249 | 10.134 | 7.881929 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.693 | 2 | 1.8051 / 25.4 | element 1 |
| 2 | 36.803 | 7.44 | 1.5891 / 61.1 | element 2 |
| 3 | -90.863 | 0.12 | air |  |
| 4 | 27.115 | 4.4 | 1.5891 / 61.1 | element 3 |
| 5 | 96.972 | d5 | air |  |
| 6 | -921.159 | 0.9 | 1.6229 / 58.2 | element 4 |
| 7 | 11.497 | 3.38 | air |  |
| 8 | -18.128 | 0.9 | 1.5163 / 64.1 | element 5 |
| 9 | 15.291 | 2.63 | 1.8051 / 25.4 | element 6 |
| 10 | 76.146 | d10 | air |  |
| 11 | 34.963 | 2.56 | 1.5891 / 61.1 | element 7 |
| 12 | -69.154 | d12 | air |  |
| 13 | infinity | 2.5 | air | stop |
| 14 | 31.099 | 2.27 | 1.6935 / 53.3 | element 8 |
| 15 | 405.807 | 0.1 | air |  |
| 16 | 23.775 | 2.73 | 1.7725 / 49.7 | element 9 |
| 17 | -90.508 | 1.01 | air |  |
| 18 | -18.182 | 5.04 | 1.8051 / 25.4 | element 10 |
| 19 | 16.803 | 3.88 | air |  |
| 20 | 67.616 | 4.89 | 1.6935 / 53.3 | element 11 |
| 21 | -14.905 | 0.1 | air |  |
| 22 | 13.89 | 4.9 | 1.7725 / 49.7 | element 12 |
| 23 | -30.63 | 0.16 | air |  |
| 24 | -28.867 | 0.8 | 1.8051 / 25.4 | element 13 |
| 25 | 58.855 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.70759 | mm | 0.0348 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 14.697 | mm | 0.0588 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 24.81663 | mm | 0.0993 | printed | Embodiment 2 in text.md |
| f_a | focal length of the first group | surfaces 1 to 5 | 41.37 | mm | 0.124 | printed | text.md, below the table |
| f_b | focal length of the second group | surfaces 6 to 10 | -12.6 | mm | 0.038 | printed | text.md, below the table |
| f_c | focal length of the third group | surfaces 11 to 12 | 39.78 | mm | 0.119 | printed | text.md, below the table |
| f_d | focal length of the fourth group | surfaces 14 to 25 | 14.15 | mm | 0.042 | printed | text.md, below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index and Abbe number are printed one line below the space they belong to; put back by one
  line the lens has the printed focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
