# Zoom lens, 13 elements, 14 to 42 mm

- lens: US4701034A/embodiment-5
- source: US4701034A
- example: Embodiment 5, in text.md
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
| 1 | 14 | not given | not given | 0.6 | 12.8886 | 4.5293 | 23.294015 |
| 2 | 24.25 | not given | not given | 8.516 | 5.006 | 4.484 | 23.306075 |
| 3 | 42 | not given | not given | 14.296 | 2.865 | 0.854 | 23.29012 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.6129 | 1.16 | 1.80518 / 25.43 | element 1 |
| 2 | 29.2181 | 7.3 | 1.62012 / 49.66 | element 2 |
| 3 | -246.0953 | 0.17 | air |  |
| 4 | 28.4664 | 5.6 | 1.62012 / 49.66 | element 3 |
| 5 | 217.2658 | d5 | air |  |
| 6 | 34.0022 | 1.04 | 1.734 / 51.49 | element 4 |
| 7 | 11.4972 | 3.95 | air |  |
| 8 | -20.9945 | 1.04 | 1.6935 / 53.23 | element 5 |
| 9 | 16.3829 | 3.1 | 1.84666 / 23.88 | element 6 |
| 10 | 646.6454 | d10 | air |  |
| 11 | -14.2623 | 1 | 1.6968 / 55.52 | element 7 |
| 12 | -30.9806 | d12 | air |  |
| 13 | 50.7675 | 2.6656 | 1.7495 / 35.27 | element 8 |
| 14 | -30.6539 | 0.5921 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 19.184 | 5.6618 | 1.6935 / 53.23 | element 9 |
| 17 | 3649.8366 | 0.8 | air |  |
| 18 | -24.4207 | 1.4073 | 1.84666 / 23.88 | element 10 |
| 19 | 18.4904 | 3.8044 | air |  |
| 20 | 80.9804 | 3 | 1.56873 / 63.16 | element 11 |
| 21 | -23.6744 | 4.32 | air |  |
| 22 | -81.0091 | 3.6442 | 1.48749 / 70.15 | element 12 |
| 23 | -19.6764 | 0.1342 | air |  |
| 24 | 28.3524 | 3.3101 | 1.48749 / 70.15 | element 13 |
| 25 | -150.6774 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 23.3 | mm | 0.0932 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 24.25 | mm | 0.097 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.3 | mm | 0.0932 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 23.3 | mm | 0.0932 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
