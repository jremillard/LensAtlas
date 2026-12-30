# Zoom lens, 11 elements, 9.75 to 28 mm, f/1.03 to 1.76

- lens: US5009491A/embodiment-16
- source: US5009491A
- example: Embodiment 16 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.75 to 28
- f_number: 1.03 to 1.76
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 9.75 to 28 mm at f/1.03 to 1.76. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d21 |
|---|---|---|---|---|---|
| 1 | 9.75 | 1.03 | 31.861 | 1.5 | 0.02660631 |
| 2 | 15 | 1.24 | 15.773 | 8.641 | 0.02666502 |
| 3 | 28 | 1.76 | 1.9 | 26.325 | 0.02679708 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 498.738 | 1.2 | 1.691 / 54.8 | element 1 |
| 2 | 46.086 | 1.9 | air |  |
| 3 | -86.045 | 1.2 | 1.691 / 54.8 | element 2 |
| 4 | 23.843 | 3.4 | 1.7552 / 27.5 | element 3 |
| 5 | 79.93 | d5 | air |  |
| 6 | 144.02 | 2.8 | 1.713 / 53.9 | element 4 |
| 7 | -54.318 | 0.1 | air |  |
| 8 | 36.851 | 4.9 | 1.713 / 53.9 | element 5 |
| 9 | -24.082 | 1.1 | 1.80518 / 25.4 | element 6 |
| 10 | -102.904 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 11.333 | 5 | 1.7725 / 49.8 | element 7 |
| 13 | 12.134 | 2.5 | air |  |
| 14 | -37.157 | 1.5 | 1.7569 / 29.7 | element 8 |
| 15 | 9.871 | 2.6 | air |  |
| 16 | -258.654 | 2 | 1.713 / 53.9 | element 9 |
| 17 | -16.929 | 0.1 | air |  |
| 18 | 16.67 | 2.9 | 1.713 / 53.9 | element 10 |
| 19 | -22.962 | 2 | air |  |
| 20 | infinity | 8.5 | 1.45851 / 67.9 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.75 | mm | 0.039 | printed | Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints r_18 = -16.67. It is 16.67: without the minus sign all three focal lengths follow
  within 0.01 % and the image stays in place, as printed the lens does not work.
- The table was read by an AI from the text of the patent and traced before it was taken.
