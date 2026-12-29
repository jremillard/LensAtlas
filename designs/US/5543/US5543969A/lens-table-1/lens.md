# Zoom lens, 10 elements, 6.15 to 17.5 mm, f/2.1 to 2.4

- lens: US5543969A/lens-table-1
- source: US5543969A
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.15 to 17.5
- f_number: 2.1 to 2.4
- half_field_deg: 26.5 to 9.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 6.15 to 17.5 mm at f/2.1 to 2.4, with a
half field of 26.5 to 9.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 6.15 | 2.1 | 26.5 | 2.3 | 20.47 | 2.01 | 0.000048 |
| 2 | 12 | 2 | 13.8 | 10.12 | 8.58 | 6.09 | -0.010223 |
| 3 | 17.5 | 2.4 | 9.6 | 11.22 | 3.02 | 10.54 | -0.012886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.795 | 1.4 | 1.80518 / 25.4 | element 1 |
| 2 | 20.91 | 0.45 | air |  |
| 3 | 31.73 | 2.69 | 1.6968 / 55.5 | element 2 |
| 4 | -135.229 | d4 | air |  |
| 5 | 45.427 | 1 | 1.83481 / 42.7 | element 3 |
| 6 | 6.656 | 2.72 | air |  |
| 7 | -20.299 | 0.9 | 1.7725 / 49.6 | element 4 |
| 8 | 44.075 | 1.11 | air |  |
| 9 | 17.912 | 2.4 | 1.84666 / 23.8 | element 5 |
| 10 | -357.973 | d10 | air |  |
| 11 | -311.568 | 2.02 | 1.804 / 46.6 | element 6 |
| 12 | -23.121 | 0.1 | air |  |
| 13 | 15.462 | 2.63 | 1.7725 / 49.6 | element 7 |
| 14 | -77.216 | 0.49 | air |  |
| 15 | -25.865 | 1.1 | 1.80518 / 25.4 | element 8 |
| 16 | 127.915 | 3.67 | air |  |
| 17 | 33.345 | 1 | 1.84666 / 23.8 | element 9 |
| 18 | 10.55 | 0.55 | air |  |
| 19 | 18.179 | 2.6 | 1.6968 / 55.5 | element 10 |
| 20 | -15.998 | d20 | air |  |
| 21 | infinity | 16.2 | 1.49782 / 66.8 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.15 | mm | 0.0246 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
