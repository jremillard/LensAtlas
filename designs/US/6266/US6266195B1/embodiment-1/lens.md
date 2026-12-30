# Zoom lens, 15 elements, 5.9224 to 80.233 mm

- lens: US6266195B1/embodiment-1
- source: US6266195B1
- example: Embodiment 1, table 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9224 to 80.233
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 5.9224 to 80.233 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d13 | d28 |
|---|---|---|---|---|---|
| 1 | 5.9224 | 1.025 | 46.032 | 5.9857 | 0.07636405 |
| 2 | 23.662 | 32.949 | 9.999 | 10.0954 | 0.08012728 |
| 3 | 80.233 | 46.118 | 4.95 | 1.975128 | 0.09497806 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.8851 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 56.822 | 12.29879 | 1.671 / 57.2 | element 2 |
| 3 | -283.192 | 0.87806 | air |  |
| 4 | 53.1924 | 6.0201 | 1.6968 / 55.6 | element 3 |
| 5 | 147.2384 | d5 | air |  |
| 6 | 61.5379 | 0.9 | 1.83481 / 42.7 | element 4 |
| 7 | 17.3617 | 5.99065 | air |  |
| 8 | -24.4566 | 1 | 1.804 / 46.6 | element 5 |
| 9 | 17.012 | 4.4668 | 1.84666 / 23.9 | element 6 |
| 10 | -270.314 | d10 | air |  |
| 11 | -26.1669 | 1 | 1.804 / 46.6 | element 7 |
| 12 | 59.7 | 2.48958 | 1.84666 / 23.9 | element 8 |
| 13 | -240.224 | d13 | air |  |
| 14 | infinity | 4.18266 | air | stop |
| 15 | -214.521 | 2.25905 | 1.62041 / 60.3 | element 9 |
| 16 | -41.3048 | 1.12621 | air |  |
| 17 | 126.2844 | 3.69456 | 1.51742 / 52.2 | element 10 |
| 18 | -69.6535 | 1.02702 | air |  |
| 19 | 51.136 | 5.61984 | 1.51742 / 52.2 | element 11 |
| 20 | -26.2811 | 3.28335 | 1.80518 / 25.4 | element 12 |
| 21 | -113.245 | 29.83082 | air |  |
| 22 | 56.4906 | 2.82022 | 1.64328 / 47.8 | element 13 |
| 23 | -47.7222 | 0.08884 | air |  |
| 24 | 22.5869 | 3.58024 | 1.51823 / 59 | element 14 |
| 25 | -39.6143 | 1.82308 | 1.80518 / 25.4 | element 15 |
| 26 | 118.1384 | 16.75 | air |  |
| 27 | infinity | 4 | 1.51633 / 64.1 | filter |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| zoom_ratio | focal length at position 3 divided by the focal length at position 1 |  | 13 |  | 0.6 | printed | table 1 in text.md |
| ratio_4 | focal length at position 2 divided by the focal length at position 1 |  | 4 |  | 0.04 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table calls the positions 1X, 4X and 13X. It prints no focal lengths; they are calculated
  here.
- The lens is made for light of 546.1 nm. The other tables of the patent give how far the picture
  moves at 800 and 900 nm, and how far the last group moves to bring it back.
- The table prints 0.20606 mm between the cover glass and the image. The paraxial focus of the
  d-line indexes is about 0.08 mm behind the glass at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
