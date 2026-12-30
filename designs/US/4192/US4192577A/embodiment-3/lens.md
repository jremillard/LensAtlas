# Zoom lens, 13 elements, 131.5 to 51.5 mm, f/3.6

- lens: US4192577A/embodiment-3
- source: US4192577A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 131.5 to 51.5
- f_number: 3.6
- half_field_deg: 9 to 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 131.5 to 51.5 mm at f/3.6, with a half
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 131.5 | 3.6 | 9 | 34.6 | 4.2 | 2.5 | 45.004777 |
| 2 | 51.5 | 3.6 | 23.5 | 1 | 30.73 | 9.57 | 45.021532 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.57 | 1.7 | 1.8052 / 25.4 | element 1 |
| 2 | 46.5 | 5.9 | 1.67 / 57.1 | element 2 |
| 3 | 144.18 | 0.1 | air |  |
| 4 | 69.13 | 4.6 | 1.6783 / 49 | element 3 |
| 5 | 508.1 | d5 | air |  |
| 6 | -696.6 | 1.3 | 1.6968 / 55.5 | element 4 |
| 7 | 22.62 | 4.6 | air |  |
| 8 | -276.75 | 1.2 | 1.6583 / 58.5 | element 5 |
| 9 | 72.07 | 0.5 | air |  |
| 10 | 32.88 | 3 | 1.8052 / 25.4 | element 6 |
| 11 | 103.59 | d11 | air |  |
| 12 | -43.85 | 1 | 1.6783 / 49 | element 7 |
| 13 | -161.29 | 1.5 | 1.683 / 32.1 | element 8 |
| 14 | -105.49 | d14 | air |  |
| 15 | 88.54 | 3.7 | 1.6405 / 60.1 | element 9 |
| 16 | -53.51 | 0.1 | air |  |
| 17 | 37.18 | 6 | 1.5168 / 64 | element 10 |
| 18 | -44.76 | 2 | 1.8074 / 31.6 | element 11 |
| 19 | 222.8 | 27.15 | air |  |
| 20 | 217.8 | 3.5 | 1.5168 / 64 | element 12 |
| 21 | -46.41 | 8.4 | air |  |
| 22 | -23.57 | 2 | 1.5714 / 52.9 | element 13 |
| 23 | -55.25 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 131.5 | mm | 0.526 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 51.5 | mm | 0.206 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
