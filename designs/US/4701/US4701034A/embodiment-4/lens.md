# Zoom lens, 13 elements, 14 to 42 mm

- lens: US4701034A/embodiment-4
- source: US4701034A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 42
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Large aperture zoom lens system". It has
13 elements with spherical surfaces only. The focal length is 14 to 42 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 14 | not given | not given | 0.6 | 13.0418 | 4.5289 | 23.278079 |
| 2 | 24.25 | not given | not given | 8.638 | 5.272 | 4.243 | 23.292564 |
| 3 | 42 | not given | not given | 14.534 | 2.789 | 0.854 | 23.264302 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.0383 | 1.16 | 1.80518 / 25.43 | element 1 |
| 2 | 29.14 | 7.3 | 1.62012 / 49.66 | element 2 |
| 3 | -253.15 | 0.17 | air |  |
| 4 | 28.6874 | 5.6 | 1.62012 / 49.66 | element 3 |
| 5 | 210.2929 | d5 | air |  |
| 6 | 30.363 | 1.04 | 1.734 / 51.49 | element 4 |
| 7 | 11.3638 | 3.95 | air |  |
| 8 | -21.4761 | 1.04 | 1.6935 / 53.23 | element 5 |
| 9 | 17.0207 | 3.1 | 1.84666 / 23.88 | element 6 |
| 10 | 1069.1825 | d10 | air |  |
| 11 | -14.1675 | 1 | 1.6968 / 55.52 | element 7 |
| 12 | -36.27 | d12 | air |  |
| 13 | 55.6389 | 2.6729 | 1.7495 / 35.27 | element 8 |
| 14 | -31.9536 | 0.6353 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 21.0858 | 5.0173 | 1.6935 / 53.23 | element 9 |
| 17 | -708.965 | 0.8 | air |  |
| 18 | -27.0343 | 1.4021 | 1.84666 / 23.88 | element 10 |
| 19 | 19.195 | 1.9053 | air |  |
| 20 | 45.3739 | 3 | 1.56873 / 63.16 | element 11 |
| 21 | -24.8871 | 6.676 | air |  |
| 22 | -119.5541 | 3.6491 | 1.48749 / 70.15 | element 12 |
| 23 | -20.375 | 0.1342 | air |  |
| 24 | 28.5509 | 3.3004 | 1.48749 / 70.15 | element 13 |
| 25 | -144.4908 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.3 | mm | 0.0932 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 24.25 | mm | 0.097 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.3 | mm | 0.0932 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.3 | mm | 0.0932 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
