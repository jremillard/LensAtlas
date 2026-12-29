# Zoom lens, 12 elements, 72.5 to 48.3 mm, f/3 to 2.5

- lens: US5914820A/embodiment-6
- source: US5914820A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.5 to 48.3
- f_number: 3 to 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 72.5 to 48.3 mm at f/3 to 2.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d15 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 72.5 | 3 | not given | 4 | 22.286 | 8 | 8.709688 |
| 2 | 59 | 2.7 | not given | 17.378 | 11.254 | 16 | 8.709099 |
| 3 | 48.3 | 2.5 | not given | 33.322 | 2.5 | 20 | 8.708316 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 288.002 | 3 | 1.67 / 57.07 | element 1 |
| 2 | 38.467 | 9 | air |  |
| 3 | 43.775 | 6 | 1.74 / 28.26 | element 2 |
| 4 | 57.39 | d4 | air |  |
| 5 | 147.083 | 6 | 1.62041 / 60.29 | element 3 |
| 6 | -220.402 | 1 | air |  |
| 7 | 91.196 | 6 | 1.62041 / 60.29 | element 4 |
| 8 | -48.341 | 2 | 1.84666 / 23.82 | element 5 |
| 9 | -100.812 | d9 | air |  |
| 10 | 51.843 | 5 | 1.77551 / 37.9 | element 6 |
| 11 | -747.669 | 2 | air |  |
| 12 | 2562.985 | 2 | 1.5168 / 64.2 | element 7 |
| 13 | 35.108 | 8 | air |  |
| 14 | -53.142 | 3 | 1.58144 / 40.89 | element 8 |
| 15 | 60.025 | d15 | air |  |
| 16 | -114.822 | 7 | 1.62041 / 60.29 | element 9 |
| 17 | -47.857 | 0.1 | air |  |
| 18 | 407.03 | 12 | 1.62041 / 60.29 | element 10 |
| 19 | -40.074 | 2 | 1.7552 / 27.51 | element 11 |
| 20 | -105.152 | 0.1 | air |  |
| 21 | 82.741 | 8 | 1.62041 / 60.29 | element 12 |
| 22 | -596.403 | 5 | air |  |
| 23 | infinity | 40 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.5 | mm | 0.29 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 59 | mm | 0.236 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
