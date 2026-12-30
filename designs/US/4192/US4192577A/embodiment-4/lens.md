# Zoom lens, 12 elements, 65.75 to 25.8 mm, f/3.6

- lens: US4192577A/embodiment-4
- source: US4192577A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 65.75 to 25.8
- f_number: 3.6
- half_field_deg: 9 to 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 65.75 to 25.8 mm at f/3.6, with a half
field of 9 to 23.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 65.75 | 3.6 | 9 | 18.46 | 2.02 | 1.55 | 24.757478 |
| 2 | 25.8 | 3.6 | 23.5 | 1.65 | 15.71 | 4.65 | 24.775931 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.96 | 1.2 | 1.8052 / 25.4 | element 1 |
| 2 | 23.89 | 4 | 1.67 / 57.1 | element 2 |
| 3 | 77.57 | 0.05 | air |  |
| 4 | 36.71 | 3 | 1.6783 / 49 | element 3 |
| 5 | 233.83 | d5 | air |  |
| 6 | -959 | 0.85 | 1.6968 / 55.5 | element 4 |
| 7 | 11.38 | 2.8 | air |  |
| 8 | -167.78 | 0.8 | 1.6583 / 58.5 | element 5 |
| 9 | 32.71 | 0.2 | air |  |
| 10 | 16.66 | 2.5 | 1.8052 / 25.4 | element 6 |
| 11 | 52.76 | d11 | air |  |
| 12 | -23.44 | 0.85 | 1.67 / 57.1 | element 7 |
| 13 | -67.24 | d13 | air |  |
| 14 | 45 | 2.8 | 1.6214 / 61.3 | element 8 |
| 15 | -30.52 | 0.05 | air |  |
| 16 | 17.52 | 3.75 | 1.5168 / 64 | element 9 |
| 17 | -22.58 | 1 | 1.8074 / 31.6 | element 10 |
| 18 | 136.35 | 10.3 | air |  |
| 19 | 151.27 | 2.3 | 1.6214 / 61.3 | element 11 |
| 20 | -21.71 | 3.85 | air |  |
| 21 | -11.63 | 1 | 1.67 / 47.2 | element 12 |
| 22 | -25.55 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 65.75 | mm | 0.263 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 25.8 | mm | 0.103 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
