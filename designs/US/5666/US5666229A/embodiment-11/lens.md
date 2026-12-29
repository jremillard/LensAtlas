# Zoom lens, 10 elements, 38.619 to 109.945 mm, f/4 to 8.2

- lens: US5666229A/embodiment-11
- source: US5666229A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 38.619 to 109.945
- f_number: 4 to 8.2
- half_field_deg: 29.4 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 10
elements with spherical surfaces only. The focal length is 38.619 to 109.945 mm at f/4 to 8.2, with
a half field of 29.4 to 10.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.619 | 4 | 29.4 | 2.125 | 4.375 | 4.1434 | 15.9476 | 9.931692 |
| 2 | 109.9455 | 8.2 | 10.8 | 16.5725 | 1.875 | 6.6434 | 1.5 | 51.62792 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.2237 | 3.875 | 1.5186 / 69.98 | element 1 |
| 2 | -38.2584 | 1.5 | 1.86074 / 23.01 | element 2 |
| 3 | -65.4191 | d3 | air |  |
| 4 | -22.06 | 1.25 | 1.77279 / 49.45 | element 3 |
| 5 | 16.25 | 0.875 | air |  |
| 6 | 17.29 | 1.875 | 1.80518 / 25.35 | element 4 |
| 7 | 78.6427 | 0.625 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 99.3991 | 1.75 | 1.56883 / 56.05 | element 5 |
| 10 | -26.2202 | d10 | air |  |
| 11 | 56.0487 | 3.846 | 1.5186 / 69.98 | element 6 |
| 12 | -10.7462 | 1.5 | 1.80518 / 25.35 | element 7 |
| 13 | -18.9186 | d13 | air |  |
| 14 | -56.7251 | 2.875 | 1.80518 / 25.35 | element 8 |
| 15 | -23.4677 | 2.354 | air |  |
| 16 | -26.0576 | 1.375 | 1.84042 / 43.35 | element 9 |
| 17 | -47.4149 | 2.675 | air |  |
| 18 | -18.3407 | 1.5 | 1.77279 / 49.45 | element 10 |
| 19 | 697.3458 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.619 | mm | 0.154 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 109.9455 | mm | 0.44 | printed | lens table of Embodiment 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.947 | mm | 0.0398 | printed | lens table of Embodiment 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.466 | mm | 0.218 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 51.6279). The
  other printed values fit.
