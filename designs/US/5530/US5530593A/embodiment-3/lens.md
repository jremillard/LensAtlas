# Zoom lens, 12 elements, 40 to 90.001 mm, f/4.17 to 7.23

- lens: US5530593A/embodiment-3
- source: US5530593A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40 to 90.001
- f_number: 4.17 to 7.23
- half_field_deg: 27.98 to 13.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 40 to 90.001 mm at f/4.17 to 7.23, with a half field of 27.98 to
13.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 40 | 4.17 | 27.98 | 3.453 | 1.7456 | 14.5896 | 9.880008 |
| 2 | 60.0002 | not given | not given | 7.7565 | 3.1801 | 9.0052 | 24.072818 |
| 3 | 90.001 | 7.23 | 13.14 | 13.8317 | 5.2051 | 4.3151 | 40.916138 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -117.413 | 1.5 | 1.80384 / 33.9 | element 1 |
| 2 | 33.668 | 1 | air |  |
| 3 | 33.691 | 5.3 | 1.62041 / 60.1 | element 2 |
| 4 | -45.434 | 0.1 | air |  |
| 5 | 28.965 | 2.6 | 1.62041 / 60.1 | element 3 |
| 6 | 64.438 | d6 | air |  |
| 7 | -22.813 | 1.1 | 1.80411 / 46.5 | element 4 |
| 8 | 13.717 | 3.1 | 1.74077 / 27.6 | element 5 |
| 9 | -92.593 | 0.8 | air |  |
| 10 | -777.56 | 2 | 1.5168 / 64.1 | element 6 |
| 11 | -19.125 | d11 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -14.37 | 5.7 | 1.5186 / 69.9 | element 7 |
| 14 | -9.069 | 1.4 | 1.86074 / 23 | element 8 |
| 15 | -13.774 | 0.1 | air |  |
| 16 | 70.726 | 2.7 | 1.5186 / 69.9 | element 9 |
| 17 | -26.349 | d17 | air |  |
| 18 | -42.936 | 3.4 | 1.7552 / 27.6 | element 10 |
| 19 | -18.726 | 2.2 | air |  |
| 20 | -17.565 | 1.3 | 1.84042 / 43.3 | element 11 |
| 21 | -81.915 | 4 | air |  |
| 22 | -18.575 | 1.4 | 1.713 / 53.9 | element 12 |
| 23 | -67.331 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 60.0002 | mm | 0.24 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 90.001 | mm | 0.36 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
