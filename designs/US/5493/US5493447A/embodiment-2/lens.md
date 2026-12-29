# Zoom lens, 10 elements, 39 to 107 mm, f/4.3 to 8.1

- lens: US5493447A/embodiment-2
- source: US5493447A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 107
- f_number: 4.3 to 8.1
- half_field_deg: 29.1 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Small-sized zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 39 to 107 mm at f/4.3 to 8.1, with a half field of 29.1
to 11.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 4.3 | 29.1 | 1.9807 | 5.0757 | 15.3649 | 7.856198 |
| 2 | 70 | 6.2 | 16.8 | 12.7342 | 3.0925 | 6.5946 | 27.059589 |
| 3 | 107 | 8.1 | 11.2 | 19.5764 | 1.3348 | 1.5101 | 47.846178 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.3434 | 1.3 | 1.80518 / 25.35 | element 1 |
| 2 | 18.7572 | 3 | 1.62041 / 60.14 | element 2 |
| 3 | 77.7584 | d3 | air |  |
| 4 | -22.2793 | 1 | 1.77279 / 49.45 | element 3 |
| 5 | 25.0987 | 2.5 | 1.7552 / 27.61 | element 4 |
| 6 | -87.6627 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | -71.9016 | 2 | 1.62041 / 60.14 | element 5 |
| 9 | -28.6378 | 0.1 | air |  |
| 10 | 36.3811 | 3 | 1.5186 / 69.98 | element 6 |
| 11 | -11.785 | 1 | 1.78472 / 25.8 | element 7 |
| 12 | -20.2043 | d12 | air |  |
| 13 | -47.1951 | 2.6 | 1.78472 / 25.8 | element 8 |
| 14 | -20.9986 | 1 | air |  |
| 15 | -30.3294 | 1.3 | 1.7481 / 52.3 | element 9 |
| 16 | -326.1027 | 4.6 | air |  |
| 17 | -15 | 1.2 | 1.713 / 53.93 | element 10 |
| 18 | -66.0303 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.8564 | mm | 0.0314 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.06 | mm | 0.108 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.428 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.8471 | mm | 0.191 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
