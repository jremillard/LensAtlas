# Photographic lens, 7 elements, 41.4 mm, f/4.2

- lens: US4708442A/embodiment-1-with-auxiliary-lens
- source: US4708442A
- example: Embodiment 1, with the auxiliary lens group in text.md
- type: photographic lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.4
- f_number: 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Olympus Optical Co., Ltd. from the patent "Varifocal lens system". It has 7
elements with spherical surfaces only. The focal length is 41.4 mm at f/4.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.9797 | 3.0523 | 1.6968 / 55.52 | element 1 |
| 2 | 49.9217 | 1.651 | air |  |
| 3 | -43.5413 | 1.177 | 1.78472 / 25.71 | element 2 |
| 4 | 48.9441 | 2.7464 | air |  |
| 5 | 63.3544 | 3.1692 | 1.70154 / 41.24 | element 3 |
| 6 | -33.4777 | 0.3413 | air |  |
| 7 | infinity | 2.3213 | air | stop |
| 8 | -34.549 | 1.6106 | 1.883 / 40.76 | element 4 |
| 9 | -8.6019 | 0.2 | air |  |
| 10 | -7.96 | 0.9386 | 1.5927 / 35.29 | element 5 |
| 11 | -42.9467 | 1.525 | air |  |
| 12 | -10.2276 | 1.0648 | 1.7432 / 49.31 | element 6 |
| 13 | -32.0486 | 0.2143 | air |  |
| 14 | -83.898 | 1.1 | 1.834 / 37.16 | element 7 |
| 15 | -29.0152 | 25.20945 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.4 | mm | 0.166 | printed | Embodiment 1, with the auxiliary lens group in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the Abbe number of element 2 is 25.71, the table with the auxiliary lens group
  has 25.17. The table of the same lens without this group has 25.71. The focal length does not
  depend on it.
- Embodiment 1 with the auxiliary lens group (surfaces 8 to 11 here) put in behind the stop.
- Misprint corrected: the radius of surface 10 (R3 of the auxiliary group) is -7.96, the patent text
  has -7.76. With it the printed focal length of 41.4 mm follows, and the image falls 25.21 mm
  behind the last surface, just as without the auxiliary group.
- The table was read by an AI from the text of the patent and traced before it was taken.
