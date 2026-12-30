# Zoom lens, 15 elements, 11.7 to 70 mm, f/1.4

- lens: US4699474A/embodiment-8
- source: US4699474A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.7 to 70
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 11.7 to 70 mm at f/1.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1.715 behind surface 16, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d28 |
|---|---|---|---|---|---|
| 1 | 11.7 | 1.192 | 26.433 | 5.078 | 17.09527 |
| 2 | 27.97 | 16.901 | 7.757 | 8.044 | 17.09613 |
| 3 | 70 | 26.686 | 4.842 | 1.174 | 17.09664 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.892 | 2 | 1.80518 / 25.5 | element 1 |
| 2 | 42.451 | 9.5 | 1.58913 / 61.3 | element 2 |
| 3 | -238.445 | 0.2 | air |  |
| 4 | 36.485 | 7.24 | 1.58913 / 61.3 | element 3 |
| 5 | 151.406 | d5 | air |  |
| 6 | 99.396 | 0.9 | 1.6968 / 55.5 | element 4 |
| 7 | 14.933 | 4.55 | air |  |
| 8 | -24.269 | 0.8 | 1.6968 / 55.5 | element 5 |
| 9 | 19.89 | 3.2 | 1.80518 / 25.5 | element 6 |
| 10 | 249.966 | d10 | air |  |
| 11 | -20.788 | 0.95 | 1.48749 / 70.4 | element 7 |
| 12 | -157.715 | d12 | air |  |
| 13 | -219.488 | 2.9 | 1.58913 / 61.3 | element 8 |
| 14 | -26.578 | 0.1 | air |  |
| 15 | 79.647 | 2.25 | 1.58913 / 61.3 | element 9 |
| 16 | -162.082 | 3.43 | air |  |
| 17 | 21.365 | 4.35 | 1.58913 / 61.3 | element 10 |
| 18 | -2006.826 | 0.3 | air |  |
| 19 | 46.053 | 2.3 | 1.5168 / 64.2 | element 11 |
| 20 | 74.384 | 1.67 | air |  |
| 21 | -51.211 | 1.28 | 1.80518 / 25.5 | element 12 |
| 22 | 359.565 | 10.1 | air |  |
| 23 | -280.177 | 1.03 | 1.80518 / 25.5 | element 13 |
| 24 | 19.987 | 2.95 | air |  |
| 25 | 47.128 | 2.8 | 1.6968 / 55.5 | element 14 |
| 26 | -27.014 | 0.15 | air |  |
| 27 | 17.691 | 2.23 | 1.6968 / 55.5 | element 15 |
| 28 | 43.155 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.7 | mm | 0.0468 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 27.97 | mm | 0.112 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the fourth and the fifth lens unit, which is between
  surfaces 16 and 17, without a distance. The middle of the space is taken.
- The patent draws its curves with a glass plate of 6 mm (index 1.51680) in front of the image. It
  is not in the table and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
