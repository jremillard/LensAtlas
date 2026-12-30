# Zoom lens, 20 elements, 7.09999 to 16.79752 mm

- lens: US4364642A/table-5
- source: US4364642A
- example: TABLE 5 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.09999 to 16.79752
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom element focusable zoom lens". It has 20
elements with spherical surfaces only. The focal length is 7.09999 to 16.79752 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 20. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d6 | d11 | d16 | d35 |
|---|---|---|---|---|---|
| 1 | 7.09999 | 0.4552 | 68.35847 | 1.97315 | 9.3 |
| 2 | 16.797524 | 15.4552 | 45.244 | 10.0877 | 9.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 176.92087 | 1.7 | 1.80518 / 25.4 | element 1 |
| 2 | 58.38933 | 0.36558 | air |  |
| 3 | 62.19996 | 8.5 | 1.64 / 60.1 | element 2 |
| 4 | -191.8179 | 0.2 | air |  |
| 5 | 39.6574 | 6.5 | 1.64 / 60.1 | element 3 |
| 6 | 143.01739 | d6 | air |  |
| 7 | 129.78502 | 1 | 1.713 / 53.9 | element 4 |
| 8 | 16.80761 | 5.3 | air |  |
| 9 | -34.01836 | 1.1 | 1.6968 / 55.5 | element 5 |
| 10 | 18.9559 | 4.65 | 1.80518 / 25.4 | element 6 |
| 11 | 92.16712 | d11 | air |  |
| 12 | -838.2752 | 1.19 | 1.80518 / 25.4 | element 7 |
| 13 | 52.24124 | 6.98 | 1.64 / 60.1 | element 8 |
| 14 | -38.78419 | 0.2 | air |  |
| 15 | 38.18037 | 3.71 | 1.6516 / 58.6 | element 9 |
| 16 | 307.1052 | d16 | air |  |
| 17 | -57.6057 | 0.8 | 1.65844 / 50.9 | element 10 |
| 18 | 19.4725 | 2.5 | 1.7847 / 26.2 | element 11 |
| 19 | 52.49 | 2.35 | air |  |
| 20 | infinity | 11 | 1.63854 / 55.4 | element 12 |
| 21 | infinity | 6.29 | air |  |
| 22 | 23.66123 | 3.24 | 1.762 / 40.2 | element 13 |
| 23 | 68.22152 | 2.73 | air |  |
| 24 | 11.87949 | 3.07 | 1.713 / 53.9 | element 14 |
| 25 | 19.40767 | 1.87 | 1.80518 / 25.4 | element 15 |
| 26 | 8.62434 | 6 | air |  |
| 27 | -14.71268 | 1 | 1.80518 / 25.4 | element 16 |
| 28 | 48.53416 | 3.73 | 1.691 / 54.8 | element 17 |
| 29 | -20.15659 | 0.56 | air |  |
| 30 | 95.96153 | 2.06 | 1.6668 / 33 | element 18 |
| 31 | -36.77944 | 0.1 | air |  |
| 32 | 19.73249 | 1.98 | 1.58267 / 46.4 | element 19 |
| 33 | -413.07403 | 1.2 | air |  |
| 34 | infinity | 6.8 | 1.63854 / 55.4 | element 20 |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.09999 | mm | 0.0284 | printed | TABLE 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.3 | mm | 0.04259994 | printed | TABLE 5 in text.md |
| f_2 | focal length | position 2 | 16.797524 | mm | 0.0672 | printed | TABLE 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 9.3 | mm | 0.100785144 | printed | TABLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the 9.3 mm behind the last surface. The image lies there at both positions.
- Surfaces 20, 21 and 34, 35 are plane plates of glass for the finder and the color separation.
- The text gives the zoom ratio as 2.366.
- The table was read by an AI from the text of the patent and traced before it was taken.
