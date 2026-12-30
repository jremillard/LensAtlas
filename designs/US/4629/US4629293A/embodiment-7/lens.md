# Zoom lens, 16 elements, 8 to 64 mm

- lens: US4629293A/embodiment-7
- source: US4629293A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 64
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 8 to 64 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d31 |
|---|---|---|---|---|---|
| 1 | 8 | 1.0004 | 26.9879 | 4.353 | 19.99462 |
| 2 | 22.63 | 18.066 | 7.779 | 6.499 | 19.99226 |
| 3 | 64 | 27.31 | 3.319 | 1.716 | 19.98341 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.5007 | 1.87 | 1.78472 / 25.71 | element 1 |
| 2 | 38.6265 | 13.8 | 1.62299 / 58.14 | element 2 |
| 3 | -359.3933 | 0.15 | air |  |
| 4 | 37.8232 | 8.2 | 1.62041 / 60.27 | element 3 |
| 5 | 153.8556 | d5 | air |  |
| 6 | 297.3091 | 0.9 | 1.7725 / 49.66 | element 4 |
| 7 | 13.1817 | 5 | air |  |
| 8 | -24.5364 | 1 | 1.72916 / 54.68 | element 5 |
| 9 | 12.5119 | 4.1 | 1.80518 / 25.43 | element 6 |
| 10 | -382.8361 | d10 | air |  |
| 11 | -17.4706 | 1 | 1.6968 / 55.52 | element 7 |
| 12 | -83.2942 | d12 | air |  |
| 13 | -58.7565 | 3.5 | 1.6223 / 53.2 | element 8 |
| 14 | -23.1305 | 0.15 | air |  |
| 15 | 83.8158 | 3.5 | 1.51742 / 52.41 | element 9 |
| 16 | -49.0445 | 5 | air |  |
| 17 | infinity | 1.4 | air | stop |
| 18 | 82.7336 | 3.6 | 1.51633 / 64.15 | element 10 |
| 19 | -63.131 | 0.15 | air |  |
| 20 | 40.0872 | 3.3989 | 1.51633 / 64.15 | element 11 |
| 21 | -252.9334 | 2.2493 | air |  |
| 22 | -26.3481 | 1.1206 | 1.84666 / 23.88 | element 12 |
| 23 | -134.8965 | 8.6193 | air |  |
| 24 | 49.2015 | 1.6583 | 1.84666 / 23.88 | element 13 |
| 25 | 26.8478 | 2.501 | air |  |
| 26 | -322.1967 | 2.4268 | 1.48749 / 70.15 | element 14 |
| 27 | -42.3196 | 0.1513 | air |  |
| 28 | 102.1009 | 4.2325 | 1.51633 / 64.15 | element 15 |
| 29 | -23.0642 | 0.1543 | air |  |
| 30 | 22.8337 | 2.9968 | 1.48749 / 70.15 | element 16 |
| 31 | 73.1952 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.032 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 22.63 | mm | 0.0905 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 31 is printed as -73.1952 and taken as +73.1952, like
  the last surface of embodiment 2. All focal lengths and the distance of the image (0.88 times the
  middle focal length) then follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
