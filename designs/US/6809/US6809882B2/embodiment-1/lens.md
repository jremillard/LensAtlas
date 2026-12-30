# Zoom lens, 10 elements, 2.29 to 4.58 mm, f/1.46 to 1.83

- lens: US6809882B2/embodiment-1
- source: US6809882B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.29 to 4.58
- f_number: 1.46 to 1.83
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 10
elements with spherical surfaces only. The focal length is 2.29 to 4.58 mm at f/1.46 to 1.83. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|
| 1 | 2.29 | 1.46 | 10.53 | 4.27 | 3.44 | 0.00261281 |
| 2 | 3.43 | 1.6 | 4.43 | 2.89 | 4.83 | -0.007431968 |
| 3 | 4.58 | 1.83 | 2.07 | 1.5 | 6.21 | -0.005343904 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.99 | 1.19 | 1.7725 / 49.6 | element 1 |
| 2 | 6.34 | 1.56 | air |  |
| 3 | 9.78 | 1.07 | 1.7725 / 49.6 | element 2 |
| 4 | 6.3 | 2.41 | air |  |
| 5 | -24.2 | 0.94 | 1.71299 / 53.8 | element 3 |
| 6 | 9.23 | 0.49 | air |  |
| 7 | 9.5 | 2.17 | 1.84665 / 23.8 | element 4 |
| 8 | 123.23 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 11.2 | 1.84 | 1.80609 / 40.9 | element 5 |
| 11 | -47.35 | 0.16 | air |  |
| 12 | 8.2 | 1.81 | 1.62041 / 60.3 | element 6 |
| 13 | 171.9 | 0.38 | air |  |
| 14 | -14.16 | 1.6 | 1.84665 / 23.8 | element 7 |
| 15 | 7.26 | 0.39 | air |  |
| 16 | 21.36 | 1.78 | 1.62041 / 60.3 | element 8 |
| 17 | -10.03 | 0.17 | air |  |
| 18 | 15.61 | 1.72 | 1.69679 / 55.5 | element 9 |
| 19 | -20.03 | d19 | air |  |
| 20 | infinity | 3.32 | 1.5168 / 64.2 | element 10 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.29 | mm | 0.00916 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 3.43 | mm | 0.0137 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 4.58 | mm | 0.0183 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
