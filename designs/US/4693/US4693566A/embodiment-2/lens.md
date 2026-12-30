# Zoom lens, 14 elements, 77.25 to 145.5 mm, f/2.9

- lens: US4693566A/embodiment-2
- source: US4693566A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 77.25 to 145.5
- f_number: 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 14 elements with
spherical surfaces only. The focal length is 77.25 to 145.5 mm at f/2.9. The table gives 3
positions.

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

| position | focal length | d5 | d10 | d13 | d24 |
|---|---|---|---|---|---|
| 1 | 145.5 | 32.69 | 1.593 | 11.503 | 45.11876 |
| 2 | 106 | 20.946 | 19.056 | 5.784 | 45.11778 |
| 3 | 77.25 | 5.343 | 31.173 | 9.271 | 45.11659 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.767 | 6.94 | 1.62041 / 60.27 | element 1 |
| 2 | -324.099 | 0.52 | air |  |
| 3 | 108.578 | 7.18 | 1.62041 / 60.27 | element 2 |
| 4 | -280.169 | 3.47 | 1.7552 / 27.51 | element 3 |
| 5 | 200.413 | d5 | air |  |
| 6 | -229.387 | 2.25 | 1.50378 / 66.81 | element 4 |
| 7 | 48.789 | 5.95 | air |  |
| 8 | -57.655 | 2.08 | 1.48749 / 70.15 | element 5 |
| 9 | 46.932 | 4 | 1.80518 / 25.43 | element 6 |
| 10 | 106.979 | d10 | air |  |
| 11 | 81.978 | 2.58 | 1.84666 / 23.88 | element 7 |
| 12 | 53.598 | 6.25 | 1.57135 / 52.92 | element 8 |
| 13 | -261.852 | d13 | air |  |
| 14 | 49.787 | 5.06 | 1.617 / 62.79 | element 9 |
| 15 | -2303.221 | 0.5 | air |  |
| 16 | 49.021 | 8.09 | 1.617 / 62.79 | element 10 |
| 17 | -41.014 | 2.12 | 1.79952 / 42.24 | element 11 |
| 18 | 44.219 | 20.68 | air |  |
| 19 | 230.521 | 5.03 | 1.66892 / 44.98 | element 12 |
| 20 | -41.385 | 10.14 | air |  |
| 21 | -30.13 | 2.37 | 1.66892 / 44.98 | element 13 |
| 22 | -811.531 | 1.27 | air |  |
| 23 | 89.995 | 3.97 | 1.6968 / 55.52 | element 14 |
| 24 | 444.145 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 145.5 | mm | 0.582 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 106 | mm | 0.424 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 77.25 | mm | 0.309 | printed | Embodiment 2 in text.md |
| f_g1 | focal length, surfaces 1 to 5 |  | 124.096 | mm | 0.4964 | printed | lens table of Embodiment 2 in text.md |
| f_g2 | focal length, surfaces 14 to 24 |  | 85.071 | mm | 0.3403 | printed | lens table of Embodiment 2 in text.md |
| f_g3 | focal length, surfaces 19 to 24 |  | 147.611 | mm | 0.5904 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text has a minus sign in front of the thickness of surface 8. A lens cannot have a negative
  thickness; the printed focal lengths follow with 2.08.
- The table was read by an AI from the text of the patent and traced before it was taken.
