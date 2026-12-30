# Zoom lens, 11 elements, 7.7207 to 73.877 mm

- lens: US6266195B1/embodiment-2
- source: US6266195B1
- example: Embodiment 2, table 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.7207 to 73.877
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 7.7207 to 73.877 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|
| 1 | 7.7207 | 2.509 | 28.127 | 3.945 | 4 | 5.770635 |
| 2 | 15.437 | 13.66 | 16.976 | 2.129 | 5.816 | 5.765245 |
| 3 | 73.877 | 28.92 | 1.716 | 7.612 | 0.333 | 5.810974 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.3485 | 2.42 | 1.84666 / 23.8 | element 1 |
| 2 | 38.932 | 9.27 | 1.713 / 53.9 | element 2 |
| 3 | -329.307 | 0.19 | air |  |
| 4 | 33.41 | 4.94 | 1.62041 / 60.3 | element 3 |
| 5 | 87.8513 | d5 | air |  |
| 6 | -210.767 | 1.01 | 1.834 / 37.2 | element 4 |
| 7 | 10.3759 | 4.13 | air |  |
| 8 | -49.962 | 1.46 | 1.51823 / 58.9 | element 5 |
| 9 | 10.652 | 3.62 | 1.84666 / 23.8 | element 6 |
| 10 | 33.6615 | d10 | air |  |
| 11 | infinity | 1.22402 | air | stop |
| 12 | 19.6292 | 2.89 | 1.744 / 44.8 | element 7 |
| 13 | 99.2266 | d13 | air |  |
| 14 | 15.6381 | 3.16 | 1.62041 / 60.3 | element 8 |
| 15 | 191.4499 | 2.23 | air |  |
| 16 | -22.6145 | 6.55 | 1.84666 / 23.8 | element 9 |
| 17 | 15.5523 | 1.01 | air |  |
| 18 | 38.9997 | 2.68 | 1.713 / 53.9 | element 10 |
| 19 | -22.4879 | 0.14 | air |  |
| 20 | 16.1943 | 2.59 | 1.755 / 52.3 | element 11 |
| 21 | infinity | d21 | air |  |
| 22 | infinity | 5 | 1.5188 / 64.2 | filter |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zoom_ratio | focal length at position 3 divided by the focal length at position 1 |  | 10 |  | 0.5 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table calls the positions 1X, 4X and 10X. It prints no focal lengths; they are calculated
  here.
- The lens is made for light of 546.1 nm. The other tables of the patent give how far the picture
  moves at 800 and 900 nm, and how far the last group moves to bring it back.
- **Doubtful values:** the spaces of the middle position. It is called 4X, but its focal length is
  only twice that of position 1. The image is at the same place as at the other positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
