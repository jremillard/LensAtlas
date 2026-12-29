# Zoom lens, 10 elements, 2.27 to 5.91 mm, f/1.45

- lens: US6392815B1/embodiment-1
- source: US6392815B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.27 to 5.91
- f_number: 1.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Small-sized, large-aperture, wide-angle
zoom lens". It has 10 elements with spherical surfaces only. The focal length is 2.27 to 5.91 mm at
f/1.45. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 |
|---|---|---|---|---|---|---|
| 1 | 2.27 | 1.45 | not given | 19.14 | 1 | 4.311245 |
| 2 | 5.91 | 1.45 | not given | 3.09 | 11.88 | 4.311943 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.217 | 1.2 | 1.755 / 52.3 | element 1 |
| 2 | 8.961 | 5.02 | air |  |
| 3 | -68.721 | 2.21 | 1.84665 / 23.8 | element 2 |
| 4 | -24.311 | 0.3 | air |  |
| 5 | -37.946 | 0.9 | 1.804 / 46.6 | element 3 |
| 6 | 15.135 | d6 | air |  |
| 7 | 43.209 | 2.12 | 1.84665 / 23.8 | element 4 |
| 8 | -17.642 | 3.52 | air |  |
| 9 | -7.732 | 2.85 | 1.80517 / 25.4 | element 5 |
| 10 | 63.527 | 0.06 | air |  |
| 11 | 89.568 | 3.57 | 1.71299 / 53.8 | element 6 |
| 12 | -9.899 | 0.1 | air |  |
| 13 | 32.611 | 2.31 | 1.71299 / 53.8 | element 7 |
| 14 | -32.611 | d14 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | -8.194 | 3.16 | 1.78472 / 25.7 | element 8 |
| 17 | 12.179 | 0.41 | air |  |
| 18 | 35.41 | 2.43 | 1.804 / 46.6 | element 9 |
| 19 | -11.632 | 0.22 | air |  |
| 20 | 11.904 | 3.41 | 1.71299 / 53.8 | element 10 |
| 21 | -15.771 | 1 | air |  |
| 22 | infinity | 3.3 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.27 | mm | 0.00908 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 5.91 | mm | 0.0236 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
