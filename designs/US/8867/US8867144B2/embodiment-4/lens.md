# Zoom lens, 23 elements, 71.8 to 230 mm, f/2.9

- lens: US8867144B2/embodiment-4
- source: US8867144B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.8 to 230
- f_number: 2.9
- half_field_deg: 16.95 to 5.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Inner focusing telephotographing zoom lens". It has
23 elements with spherical surfaces only. The focal length is 71.8 to 230 mm at f/2.9, with a half
field of 16.95 to 5.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 23 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d10 | d17 | d22 | d41 |
|---|---|---|---|---|---|---|---|---|
| 1 | 71.8 | 2.9 | 16.955 | 2.5167 | 12.7284 | 21.9412 | 18.1051 | 56.443814 |
| 2 | 118 | 2.9 | not given | 37.712 | 20.0434 | 15.5134 | 10.5147 | 56.363978 |
| 3 | 229.9997 | 2.9 | 5.26 | 60.9113 | 35.5626 | 1.5 | 2.501 | 56.390914 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.9039 | 2 | 1.8061 / 33.27 | element 1 |
| 2 | 98.9727 | 15 | 1.437 / 95.1 | element 2 |
| 3 | 992.0413 | 0.2 | air |  |
| 4 | 150.4149 | 7 | 1.497 / 81.61 | element 3 |
| 5 | 288.2782 | 0.2 | air |  |
| 6 | 109.2986 | 12.5 | 1.497 / 81.61 | element 4 |
| 7 | 1870.7002 | d7 | air |  |
| 8 | -776.2971 | 4.3383 | 1.90366 / 31.31 | element 5 |
| 9 | -86.4752 | 1.5 | 1.6968 / 55.46 | element 6 |
| 10 | 70.74 | d10 | air |  |
| 11 | 170.2668 | 1.3 | 1.618 / 63.39 | element 7 |
| 12 | 55.4466 | 8 | air |  |
| 13 | 113.957 | 1.3 | 1.48749 / 70.44 | element 8 |
| 14 | 38.9641 | 4.8 | 1.80518 / 25.46 | element 9 |
| 15 | 99.8184 | 4.057 | air |  |
| 16 | -59.8081 | 1.3 | 1.83481 / 42.72 | element 10 |
| 17 | 417.6836 | d17 | air |  |
| 18 | 452.6093 | 3.8 | 1.7725 / 49.62 | element 11 |
| 19 | -84.597 | 0.2 | air |  |
| 20 | 57.1824 | 7.4108 | 1.48749 / 70.44 | element 12 |
| 21 | -55.373 | 1.3 | 1.83481 / 42.72 | element 13 |
| 22 | 2673.0074 | d22 | air |  |
| 23 | infinity | 1.5 | air | stop |
| 24 | 47.4953 | 6.5818 | 1.72916 / 54.67 | element 14 |
| 25 | -218.9876 | 1.5454 | air |  |
| 26 | 42.0736 | 4.6774 | 1.497 / 81.61 | element 15 |
| 27 | 131.0314 | 1.5022 | air |  |
| 28 | -215.3921 | 1.5 | 1.8061 / 33.27 | element 16 |
| 29 | 23.66 | 8 | 1.497 / 81.61 | element 17 |
| 30 | -83.5476 | 2.1511 | air |  |
| 31 | -93.1477 | 3.7 | 1.80518 / 25.46 | element 18 |
| 32 | -32.7574 | 1 | 1.56883 / 56.04 | element 19 |
| 33 | 51.9678 | 2.1285 | air |  |
| 34 | -139.1688 | 1 | 1.60342 / 38.01 | element 20 |
| 35 | 43.4693 | 3 | air |  |
| 36 | 85.1764 | 4.95 | 1.6968 / 55.46 | element 21 |
| 37 | -45.5489 | 2.8325 | air |  |
| 38 | -29.7059 | 1.3 | 1.90366 / 31.31 | element 22 |
| 39 | -81.5868 | 0.2 | air |  |
| 40 | 200.1011 | 3.8555 | 1.84666 / 23.78 | element 23 |
| 41 | -74.7257 | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.8 | mm | 0.287 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 56.3966 | mm | 0.226 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 118 | mm | 0.472 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.3966 | mm | 0.226 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 229.9997 | mm | 0.92 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.3966 | mm | 0.226 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
