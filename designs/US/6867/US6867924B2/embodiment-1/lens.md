# Zoom lens, 16 elements, 52.5 to 202.56 mm, f/2.85 to 3.55

- lens: US6867924B2/embodiment-1
- source: US6867924B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 202.56
- f_number: 2.85 to 3.55
- half_field_deg: 12.2 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Large-aperture telephoto zoom lens". It has 16
elements with spherical surfaces only. The focal length is 52.5 to 202.56 mm at f/2.85 to 3.55,
with a half field of 12.2 to 3.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d17 | d23 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.85 | 12.2 | 12.058 | 1.08 | 25.469 | 1 | 30.765 | 0.997127 |
| 2 | 101.126 | 2.92 | 6.25 | 56.76 | 3.436 | 16.37 | 5.909 | 30.956 | 4.996205 |
| 3 | 202.556 | 3.55 | 3.1 | 77.751 | 3.693 | 1 | 1 | 55.233 | 0.994582 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 197.433 | 4.5 | 1.84666 / 23.78 | element 1 |
| 2 | 134.91 | 0.5 | air |  |
| 3 | 113.296 | 7.8 | 1.497 / 81.54 | element 2 |
| 4 | -636.535 | 0.1 | air |  |
| 5 | 109.529 | 5.9 | 1.497 / 81.54 | element 3 |
| 6 | 200.696 | d6 | air |  |
| 7 | 52.442 | 2.88 | 1.84666 / 23.78 | element 4 |
| 8 | 41.772 | 0.78 | air |  |
| 9 | 46.434 | 7.82 | 1.51633 / 64.14 | element 5 |
| 10 | 2198.854 | d10 | air |  |
| 11 | -2807.034 | 2.22 | 1.883 / 40.76 | element 6 |
| 12 | 33.949 | 3.475 | air |  |
| 13 | -57.293 | 2 | 1.48749 / 70.23 | element 7 |
| 14 | 32.774 | 5.55 | 1.84666 / 23.78 | element 8 |
| 15 | -212.446 | 2.274 | air |  |
| 16 | -35.934 | 2 | 1.7725 / 49.6 | element 9 |
| 17 | -31419.28 | d17 | air |  |
| 18 | 325.474 | 4.12 | 1.6968 / 55.53 | element 10 |
| 19 | -65.813 | 0.123 | air |  |
| 20 | 652.873 | 2.66 | 1.8061 / 40.92 | element 11 |
| 21 | 54.501 | 0.4 | air |  |
| 22 | 53.14 | 6.5 | 1.497 / 81.54 | element 12 |
| 23 | -53.14 | d23 | air |  |
| 24 | infinity | 1.29 | air | stop |
| 25 | 32.667 | 6.32 | 1.497 / 81.54 | element 13 |
| 26 | -476.751 | 1.31 | air |  |
| 27 | -68.377 | 2.62 | 1.64769 / 33.79 | element 14 |
| 28 | 120.985 | 26.966 | air |  |
| 29 | 141.279 | 5.01 | 1.6516 / 58.55 | element 15 |
| 30 | -50.112 | 12.344 | air |  |
| 31 | -28.15 | 1.88 | 1.83481 / 42.72 | element 16 |
| 32 | -48.734 | d32 | air |  |
| 33 | infinity | 4 | 1.51633 / 64.14 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 101.126 | mm | 0.405 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 202.556 | mm | 0.81 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
