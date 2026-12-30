# Zoom lens, 21 elements, 7.286 to 56.7 mm, f/1.4

- lens: US4518227A/table-3
- source: US4518227A
- example: TABLE 3 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.286 to 56.7
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by ? from the patent "Method of widening the angular field of a photographic objective
lens". It has 21 elements with spherical surfaces only. The focal length is 7.286 to 56.7 mm at
f/1.4. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d12 | d15 | d36 |
|---|---|---|---|---|---|---|
| 1 | 7.286 | 1.4 | 1.038 | 41.989 | 2.97 | 8.496913 |
| 2 | 56.7 | 1.4 | 39.728 | 3.681 | 2.589 | 8.496368 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.918 | 1.72 | 1.80518 / 25.4 | element 1 |
| 2 | 55.365 | 8.5 | 1.64 / 60.2 | element 2 |
| 3 | -198.061 | 0.1 | air |  |
| 4 | 43.354 | 5 | 1.64 / 60.2 | element 3 |
| 5 | 94.875 | d5 | air |  |
| 6 | 104.043 | 0.7 | 1.713 / 54 | element 4 |
| 7 | 19.844 | 3.2 | air |  |
| 8 | -38.74 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 36.985 | 2.3 | air |  |
| 10 | -101.786 | 0.7 | 1.72342 / 38 | element 6 |
| 11 | 16.543 | 4.5 | 1.7847 / 26.2 | element 7 |
| 12 | -72.304 | d12 | air |  |
| 13 | -27.427 | 0.6 | 1.7859 / 44.2 | element 8 |
| 14 | 24.284 | 2.5 | 1.7552 / 27.5 | element 9 |
| 15 | -199.487 | d15 | air |  |
| 16 | -319.952 | 0.6 | 1.69895 / 30.1 | element 10 |
| 17 | 276.454 | 2.5 | 1.6968 / 55.7 | element 11 |
| 18 | -33.288 | 0.1 | air |  |
| 19 | 224.854 | 1.5 | 1.64 / 60.2 | element 12 |
| 20 | -59.96 | 0.7 | air |  |
| 21 | infinity | 11 | 1.63854 / 55.4 | element 13 |
| 22 | infinity | 5.5 | air |  |
| 23 | 21.7 | 3.15 | 1.757 / 47.9 | element 14 |
| 24 | 65.65 | 0.1 | air |  |
| 25 | 11.5 | 3.88 | 1.713 / 54 | element 15 |
| 26 | 36 | 1.59 | 1.80518 / 25.4 | element 16 |
| 27 | 8.13 | 6.29 | air |  |
| 28 | -13.8 | 1.72 | 1.7847 / 26.2 | element 17 |
| 29 | 49.46 | 3.9 | 1.6779 / 53.3 | element 18 |
| 30 | -18.866 | 1.76 | air |  |
| 31 | 137.39 | 2.36 | 1.66446 / 35.8 | element 19 |
| 32 | -31.92 | 0.1 | air |  |
| 33 | 21.42 | 1.8 | 1.5927 / 35.6 | element 20 |
| 34 | 1051.429 | 1.2 | air |  |
| 35 | infinity | 6.8 | 1.63854 / 55.4 | element 21 |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.286 | mm | 0.27 | printed | TABLE 3 in text.md |
| f_2 | focal length | position 2 | 56.7 | mm | 0.27 | printed | TABLE 3 in text.md |
| fg1 | focal length of group 1, surfaces 1 to 5 |  | 68.7 | mm | 0.06 | printed | text.md, below Table 3 |
| fg2 | focal length of group 2, surfaces 6 to 12 |  | -16.2 | mm | 0.06 | printed | text.md, below Table 3 |
| fg3 | focal length of group 3, surfaces 13 to 15 |  | -38.5 | mm | 0.06 | printed | text.md, below Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the zoom lens are 7.32 and 56.93 by the table (printed 7.286 and 56.7).
- The table gives only the two ends of the zoom range.
- The two plane plates are the beam splitter for the finder and the block in front of the camera
  tube.
- The table was read by an AI from the text of the patent and traced before it was taken.
