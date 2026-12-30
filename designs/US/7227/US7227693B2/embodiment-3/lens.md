# Zoom projection lens, 14 elements, 1 to 1.2 mm, f/1.55 to 1.79

- lens: US7227693B2/embodiment-3
- source: US7227693B2
- example: Embodiment 3, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.2
- f_number: 1.55 to 1.79
- half_field_deg: 29.5 to 24.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Zoom lens and projection display
device using the zoom lens". It has 14 elements with spherical surfaces only. The focal length is 1
to 1.2 mm at f/1.55 to 1.79, with a half field of 29.5 to 24.9 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d16 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.55 | 29.5 | 0.389 | 0.481 | 0.03 | 0.03 | -0.000335 |
| 2 | 1.2 | 1.79 | 24.9 | 0.235 | 0.341 | 0.231 | 0.123 | 0.000083 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.079 | 0.197 | 1.804 / 46.6 | element 1 |
| 2 | 18.7 | 0.006 | air |  |
| 3 | 1.634 | 0.072 | 1.62041 / 60.3 | element 2 |
| 4 | 0.789 | 0.397 | air |  |
| 5 | -2.15 | 0.062 | 1.70154 / 41.2 | element 3 |
| 6 | 1.652 | d6 | air |  |
| 7 | 6.983 | 0.172 | 1.83481 / 42.7 | element 4 |
| 8 | -2.12 | 0.006 | air |  |
| 9 | 1.261 | 0.181 | 1.834 / 37.2 | element 5 |
| 10 | 30.473 | 0.054 | 1.48749 / 70.2 | element 6 |
| 11 | 0.971 | d11 | air |  |
| 12 | -1.692 | 0.05 | 1.51742 / 52.4 | element 7 |
| 13 | -4.184 | 0.006 | air |  |
| 14 | 1.72 | 0.226 | 1.6935 / 53.2 | element 8 |
| 15 | -1.078 | 0.055 | 1.80518 / 25.4 | element 9 |
| 16 | -1.726 | d16 | air |  |
| 17 | 1.426 | 0.054 | 1.7552 / 27.5 | element 10 |
| 18 | 0.923 | 0.25 | air |  |
| 19 | -0.788 | 0.052 | 1.84666 / 23.8 | element 11 |
| 20 | 1.997 | 0.362 | 1.51633 / 61.2 | element 12 |
| 21 | -0.985 | 0.006 | air |  |
| 22 | -33.469 | 0.202 | 1.834 / 37.2 | element 13 |
| 23 | -1.993 | d23 | air |  |
| 24 | 2.419 | 0.277 | 1.834 / 37.2 | element 14 |
| 25 | -5.081 | 0.325 | air |  |
| 26 | infinity | 1.25 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
