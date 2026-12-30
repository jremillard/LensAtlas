# Zoom lens, 12 elements, 9.75 to 28 mm, f/0.97 to 1.71

- lens: US5009491A/embodiment-26
- source: US5009491A
- example: Embodiment 26 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.75 to 28
- f_number: 0.97 to 1.71
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 9.75 to 28 mm at f/0.97 to 1.71. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d11 | d22 |
|---|---|---|---|---|---|
| 1 | 9.75 | 0.97 | 29.689 | 1.9 | 1.007062 |
| 2 | 15 | 1.19 | 15.035 | 9.938 | 1.007091 |
| 3 | 28 | 1.71 | 2.4 | 29.842 | 1.006921 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 254.907 | 1.2 | 1.7725 / 49.8 | element 1 |
| 2 | 72.204 | 1.5 | air |  |
| 3 | -90.326 | 1.2 | 1.7725 / 49.8 | element 2 |
| 4 | 20.147 | 2.9 | 1.84666 / 23.8 | element 3 |
| 5 | 50.677 | d5 | air |  |
| 6 | 93.503 | 1.2 | 1.84666 / 23.8 | element 4 |
| 7 | 36.155 | 3.9 | 1.7725 / 49.8 | element 5 |
| 8 | -54.437 | 0.1 | air |  |
| 9 | 38.127 | 1.2 | 1.80518 / 25.4 | element 6 |
| 10 | 20.299 | 3.9 | 1.7725 / 49.8 | element 7 |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 11.004 | 5 | 1.7725 / 49.8 | element 8 |
| 14 | 11.625 | 2.9 | air |  |
| 15 | -26.791 | 1.6 | 1.7552 / 27.5 | element 9 |
| 16 | 10.947 | 2.1 | air |  |
| 17 | -431.256 | 2.2 | 1.7725 / 49.8 | element 10 |
| 18 | -15.839 | 0.1 | air |  |
| 19 | 15.076 | 3.35 | 1.7725 / 49.8 | element 11 |
| 20 | -34.177 | 2.72 | air |  |
| 21 | infinity | 4.9 | 1.53996 / 59.7 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.75 | mm | 0.039 | printed | Embodiment 26 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | Embodiment 26 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | Embodiment 26 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints r_16 = -10.947. It is 10.947: without the minus sign all three focal lengths
  follow within 0.01 % and the image stays in place; the sister embodiment 27 has 11.288 there.
- The table was read by an AI from the text of the patent and traced before it was taken.
