# Zoom lens, 16 elements, 8 to 64 mm

- lens: US4629293A/embodiment-2
- source: US4629293A
- example: Embodiment 2 in text.md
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
- Stop: surface 18.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d13 | d30 |
|---|---|---|---|---|---|
| 1 | 8 | 1.3793 | 27.2186 | 6.1288 | 19.99999 |
| 2 | 22.63 | 19.41 | 7.158 | 8.159 | 19.99985 |
| 3 | 64 | 29.351 | 3.85 | 1.526 | 19.99968 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.1165 | 1.87 | 1.78472 / 25.71 | element 1 |
| 2 | 38.5219 | 13.5 | 1.62041 / 60.27 | element 2 |
| 3 | 25151.3683 | 0.15 | air |  |
| 4 | 42.6858 | 7.5 | 1.62041 / 60.27 | element 3 |
| 5 | 142.3524 | d5 | air |  |
| 6 | 336.5803 | 1 | 1.72916 / 54.68 | element 4 |
| 7 | 16.328 | 5.5 | air |  |
| 8 | -177.3882 | 3.4 | 1.80518 / 25.43 | element 5 |
| 9 | -20.6994 | 1 | 1.72916 / 54.68 | element 6 |
| 10 | 32.4097 | d10 | air |  |
| 11 | -15.0752 | 1 | 1.58913 / 60.97 | element 7 |
| 12 | 57.9535 | 2 | 1.80518 / 25.43 | element 8 |
| 13 | -156.4333 | d13 | air |  |
| 14 | -140.9467 | 3.2 | 1.51112 / 60.48 | element 9 |
| 15 | -23.2467 | 0.1 | air |  |
| 16 | 71.2551 | 3.2 | 1.56873 / 63.16 | element 10 |
| 17 | -54.0741 | 5 | air |  |
| 18 | infinity | 2 | air | stop |
| 19 | 37.4988 | 3.7618 | 1.48749 / 70.15 | element 11 |
| 20 | -115.2936 | 2.45 | air |  |
| 21 | -22.4039 | 1.4443 | 1.84666 / 23.88 | element 12 |
| 22 | -62.0749 | 3.5 | air |  |
| 23 | 154.4449 | 2.0593 | 1.80518 / 25.43 | element 13 |
| 24 | 32.4881 | 3.8 | air |  |
| 25 | 479.9838 | 3.12 | 1.48749 / 70.15 | element 14 |
| 26 | -31.9806 | 0.1 | air |  |
| 27 | 45.2918 | 4.64 | 1.48749 / 70.15 | element 15 |
| 28 | -28.3955 | 0.15 | air |  |
| 29 | 21.7612 | 3.5 | 1.48749 / 70.15 | element 16 |
| 30 | 75.8496 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.032 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 22.63 | mm | 0.0905 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 64 | mm | 0.256 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 23 is printed as "1.54.4449" and taken as 154.4449. All
  focal lengths then follow and the image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
