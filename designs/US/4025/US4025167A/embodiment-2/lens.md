# Zoom lens, 15 elements, 85 to 250 mm, f/5

- lens: US4025167A/embodiment-2
- source: US4025167A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 85 to 250
- f_number: 5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Telephoto-type zoom lens system". It has
15 elements with spherical surfaces only. The focal length is 85 to 250 mm at f/5. The table gives 3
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

| position | focal length | F-number | d5 | d12 | d15 | d26 |
|---|---|---|---|---|---|---|
| 1 | 85 | 5 | 1.03 | 45 | 16.71 | 54.03743 |
| 2 | 151.4 | 5 | 32.28 | 27.54 | 3 | 53.92019 |
| 3 | 250 | 5 | 48.06 | 1.49 | 13.27 | 53.91178 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.515 | 6.27 | 1.48749 / 70.2 | element 1 |
| 2 | -291.307 | 0.59 | air |  |
| 3 | 121.674 | 5.8 | 1.62041 / 60.3 | element 2 |
| 4 | -222.315 | 2.41 | 1.78472 / 25.7 | element 3 |
| 5 | 583.052 | d5 | air |  |
| 6 | -569.43 | 1.7 | 1.56873 / 63.2 | element 4 |
| 7 | 83.352 | 2 | air |  |
| 8 | infinity | 4 | 1.76182 / 26.6 | element 5 |
| 9 | -52.45 | 1.5 | 1.618 / 63.4 | element 6 |
| 10 | 69.088 | 4.51 | air |  |
| 11 | -47.831 | 1.7 | 1.56873 / 63.2 | element 7 |
| 12 | -267.438 | d12 | air |  |
| 13 | 158.234 | 5.52 | 1.62012 / 49.7 | element 8 |
| 14 | -35.438 | 1.51 | 1.72151 / 29.2 | element 9 |
| 15 | -94.092 | d15 | air |  |
| 16 | 42.042 | 5.67 | 1.49831 / 65 | element 10 |
| 17 | -325.217 | 0.6 | air |  |
| 18 | 37.123 | 10.6 | 1.54739 / 53.6 | element 11 |
| 19 | -107.794 | 2.52 | 1.8061 / 40.9 | element 12 |
| 20 | 28.663 | 39 | air |  |
| 21 | 100.383 | 7.17 | 1.59551 / 39.2 | element 13 |
| 22 | -43.65 | 3 | air |  |
| 23 | -38.74 | 2.05 | 1.72 / 43.7 | element 14 |
| 24 | 91.922 | 7.5 | air |  |
| 25 | 78.964 | 6 | 1.56384 / 60.8 | element 15 |
| 26 | -200.325 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 85 | mm | 0.34 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 151.4 | mm | 0.606 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 250 | mm | 1 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The description prints 8.663 for the radius of surface 20, the claims 28.663. With 28.663 the
  printed focal lengths of the lens and of its last group (138.25) follow.
- The printed focal lengths of the groups (126.55, -40.00, 115.55 and 138.25) follow from the table.
- The printed length of the whole lens, 238.36, is the sum of all spaces and the image distance
  (238.40).
- The table was read by an AI from the text of the patent and traced before it was taken.
