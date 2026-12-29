# Zoom lens, 11 elements, 28.5 to 68 mm

- lens: US5082360A/embodiment-4
- source: US5082360A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.5 to 68
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compound zoom lens". It has 11 elements with
spherical surfaces only. The focal length is 28.5 to 68 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.09 behind surface 12, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d20 |
|---|---|---|---|---|---|
| 1 | 28.5001 | not given | not given | 8.6857 | 8.181371 |
| 2 | 51.8202 | not given | not given | 2.9291 | 32.150846 |
| 3 | 68.0004 | not given | not given | 1.2551 | 48.779283 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.62 | 1.5 | 1.79668 / 45.4 | element 1 |
| 2 | 12.324 | 2.8 | air |  |
| 3 | 17.714 | 4.8 | 1.67163 / 38.9 | element 2 |
| 4 | -173.449 | 2.5 | air |  |
| 5 | -20.925 | 4.2 | 1.79668 / 45.4 | element 3 |
| 6 | -27.098 | 1.3 | air |  |
| 7 | 59.63 | 1 | 1.79631 / 40.9 | element 4 |
| 8 | 8.97 | 5.2 | 1.58267 / 46.5 | element 5 |
| 9 | -58.411 | 1.2 | air |  |
| 10 | 47.49 | 4.6 | 1.51823 / 59 | element 6 |
| 11 | -9.869 | 2 | 1.80518 / 25.4 | element 7 |
| 12 | -13.745 | 2.18 | air |  |
| 13 | -21.772 | 1.2 | 1.51823 / 59 | element 8 |
| 14 | -18.012 | d14 | air |  |
| 15 | -56.933 | 3.3 | 1.57501 / 41.5 | element 9 |
| 16 | -14.612 | 1.4 | air |  |
| 17 | -14.509 | 2.3 | 1.6172 / 54 | element 10 |
| 18 | 2309.522 | 4.4 | air |  |
| 19 | -11.194 | 1 | 1.62374 / 47.1 | element 11 |
| 20 | -36.683 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5001 | mm | 0.114 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.1831 | mm | 0.0327 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 51.8202 | mm | 0.207 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.1582 | mm | 0.129 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 68.0004 | mm | 0.272 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.7929 | mm | 0.195 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the seventh and the eighth lens.
