# Zoom lens, 16 elements, 52.495 to 202.528 mm, f/2.85 to 3.55

- lens: US6867924B2/embodiment-2
- source: US6867924B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.495 to 202.528
- f_number: 2.85 to 3.55
- half_field_deg: 12.2 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Large-aperture telephoto zoom lens". It has 16
elements with spherical surfaces only. The focal length is 52.495 to 202.528 mm at f/2.85 to 3.55,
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d17 | d23 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.495 | 2.85 | 12.2 | 12.271 | 1.08 | 31.006 | 1 | 31.646 |
| 2 | 101.313 | 2.92 | 6.25 | 54.838 | 5.365 | 18.87 | 9.958 | 35.294 |
| 3 | 202.528 | 3.55 | 3.1 | 90.856 | 1.494 | 1 | 1 | 51.02 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.352 | 3.88 | 1.84666 / 23.78 | element 1 |
| 2 | 102.269 | 0.5 | air |  |
| 3 | 98.299 | 7.32 | 1.497 / 81.54 | element 2 |
| 4 | -2404.845 | 0.1 | air |  |
| 5 | 152.702 | 5.55 | 1.497 / 81.54 | element 3 |
| 6 | 284.317 | d6 | air |  |
| 7 | 53.171 | 2.88 | 1.84666 / 23.78 | element 4 |
| 8 | 39.727 | 0.78 | air |  |
| 9 | 41.809 | 7.82 | 1.51633 / 64.14 | element 5 |
| 10 | -2325.181 | d10 | air |  |
| 11 | -1241.062 | 2.22 | 1.883 / 40.76 | element 6 |
| 12 | 34.009 | 3.355 | air |  |
| 13 | -85.209 | 2 | 1.48749 / 70.23 | element 7 |
| 14 | 31.029 | 5.55 | 1.84666 / 23.78 | element 8 |
| 15 | -300.286 | 1.937 | air |  |
| 16 | -39.205 | 2 | 1.7432 / 49.34 | element 9 |
| 17 | -7498.725 | d17 | air |  |
| 18 | 1994.631 | 4.12 | 1.6968 / 55.53 | element 10 |
| 19 | -79.281 | 0.117 | air |  |
| 20 | 73665.518 | 2.66 | 1.8061 / 40.92 | element 11 |
| 21 | 62.335 | 0.4 | air |  |
| 22 | 58.368 | 6.5 | 1.497 / 81.54 | element 12 |
| 23 | -51.128 | d23 | air |  |
| 24 | infinity | 1.29 | air | stop |
| 25 | 30.757 | 6.32 | 1.497 / 81.54 | element 13 |
| 26 | -554.797 | 1.355 | air |  |
| 27 | -66.122 | 2.68 | 1.64769 / 33.79 | element 14 |
| 28 | 175.835 | 22.961 | air |  |
| 29 | 188.147 | 5.01 | 1.6516 / 58.55 | element 15 |
| 30 | -45.511 | 11.344 | air |  |
| 31 | -25.293 | 1.88 | 1.83481 / 42.72 | element 16 |
| 32 | -47.49 | d32 | air |  |
| 33 | infinity | 4 | 1.51633 / 64.14 |  |
| 34 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.495 | mm | 0.21 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 101.313 | mm | 0.405 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 202.528 | mm | 0.81 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
