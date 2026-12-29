# Zoom lens, 18 elements, 200 to 599.998 mm, f/5.6

- lens: US5136430A/embodiment-4
- source: US5136430A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 200 to 599.998
- f_number: 5.6
- half_field_deg: 6.2 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Inner focusing type telephoto zoom lens". It has
18 elements with spherical surfaces only. The focal length is 200 to 599.998 mm at f/5.6, with a
half field of 6.2 to 2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 26. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d15 | d20 | d23 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 200 | 5.6 | 6.2 | 5.085 | 74.959 | 5.954 | 116.495313 |
| 2 | 399.999 | 5.6 | not given | 39.972 | 37.109 | 8.916 | 116.494029 |
| 3 | 599.998 | 5.6 | 2 | 51.319 | 0.569 | 34.109 | 116.490593 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 306.274 | 12 | 1.49782 / 82.6 | element 1 |
| 2 | -856.901 | 0.5 | air |  |
| 3 | 139.117 | 5.6 | 1.75692 / 31.7 | element 2 |
| 4 | 94.5 | 20 | 1.49782 / 82.6 | element 3 |
| 5 | 587.538 | 68.558 | air |  |
| 6 | -906.01 | 3.5 | 1.72 / 50.3 | element 4 |
| 7 | 154.841 | 6 | air |  |
| 8 | -406.52 | 3.5 | 1.74443 / 49.5 | element 5 |
| 9 | 190 | 6 | 1.68893 / 31.1 | element 6 |
| 10 | -528.609 | 27.72 | air |  |
| 11 | 234.078 | 5.5 | 1.6228 / 57 | element 7 |
| 12 | -719.345 | 0.2 | air |  |
| 13 | 215.355 | 3.6 | 1.7552 / 27.6 | element 8 |
| 14 | 145 | 7.2 | 1.5186 / 70.1 | element 9 |
| 15 | -417.63 | d15 | air |  |
| 16 | 7497.915 | 2.1 | 1.67025 / 57.6 | element 10 |
| 17 | 71.432 | 5 | air |  |
| 18 | -75.818 | 2.3 | 1.713 / 54 | element 11 |
| 19 | 65 | 4 | 1.86074 / 23 | element 12 |
| 20 | 350.389 | d20 | air |  |
| 21 | 147.921 | 7.2 | 1.48749 / 70.2 | element 13 |
| 22 | -48 | 2.4 | 1.68893 / 31.1 | element 14 |
| 23 | -95.814 | d23 | air |  |
| 24 | 64.7 | 4.6 | 1.51823 / 59 | element 15 |
| 25 | 107.229 | 52.4 | air |  |
| 26 | 120 | 4.7 | 1.6228 / 57 | element 16 |
| 27 | -158 | 14.8 | air |  |
| 28 | -65.7 | 1.8 | 1.79668 / 45.4 | element 17 |
| 29 | 63 | 5.5 | 1.6172 / 54 | element 18 |
| 30 | -117.108 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 116.495 | mm | 0.466 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 399.999 | mm | 1.6 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 116.494 | mm | 0.466 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 599.998 | mm | 2.4 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 116.494 | mm | 0.466 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies in the sixth lens group, close to the image. It does not
  say at what distance, so surface 26 next to it is used.
