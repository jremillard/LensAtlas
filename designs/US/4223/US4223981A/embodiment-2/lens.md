# Zoom lens, 12 elements, 80 to 200 mm, f/2.8

- lens: US4223981A/embodiment-2
- source: US4223981A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 80 to 200
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Telephoto zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 80 to 200 mm at f/2.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 80 | 2.8 | not given | 2.602 | 51.7 | 24.771 | 40.057696 |
| 2 | 140 | 2.8 | not given | 49.422 | 26.918 | 2.733 | 40.057762 |
| 3 | 200 | 2.8 | not given | 68.15 | 2.137 | 8.787 | 40.057135 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208 | 7 | 1.56384 / 60.8 | element 1 |
| 2 | -670.997 | 0.5 | air |  |
| 3 | 270 | 8.8 | 1.58913 / 61.2 | element 2 |
| 4 | -189 | 3.1 | 1.80518 / 25.5 | element 3 |
| 5 | -1224.803 | d5 | air |  |
| 6 | -400 | 5.45 | 1.7552 / 27.5 | element 4 |
| 7 | -62.67 | 1.45 | 1.5168 / 64.2 | element 5 |
| 8 | 83.1 | 7.5 | air |  |
| 9 | -63.1 | 1.75 | 1.58913 / 61.2 | element 6 |
| 10 | 232.646 | d10 | air |  |
| 11 | 230 | 7 | 1.6583 / 57.3 | element 7 |
| 12 | -47.5 | 1.45 | 1.79504 / 28.4 | element 8 |
| 13 | -119.067 | d13 | air |  |
| 14 | 42.65 | 7.5 | 1.67025 / 57.5 | element 9 |
| 15 | 227.085 | 4.3 | air |  |
| 16 | -525 | 2.5 | 1.80518 / 25.5 | element 10 |
| 17 | 362.749 | 50.2 | air |  |
| 18 | -24.1 | 2.4 | 1.713 / 53.9 | element 11 |
| 19 | -42.323 | 0.4 | air |  |
| 20 | 88 | 4.3 | 1.77279 / 49.7 | element 12 |
| 21 | -653.578 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.32 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.058 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 140 | mm | 0.56 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.058 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 200 | mm | 0.8 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.058 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
