# Zoom lens, 16 elements, 81.995 to 195.995 mm, f/2.89

- lens: US5666230A/embodiment-2
- source: US5666230A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.995 to 195.995
- f_number: 2.89
- half_field_deg: 15.05 to 6.1
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 16 elements with spherical
surfaces only. The focal length is 81.995 to 195.995 mm at f/2.89, with a half field of 15.05 to 6.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 81.9953 | 2.89 | 15.05 | 3.1983 | 24.554 | 18.5793 | 59.473863 |
| 2 | 134.9969 | 2.89 | not given | 28.3818 | 14.8062 | 3.1436 | 59.474457 |
| 3 | 195.9952 | 2.89 | 6.1 | 40.507 | 3.5877 | 2.2369 | 59.475233 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.933 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 72.817 | 10.3 | 1.49782 / 82.6 | element 2 |
| 3 | -1208.506 | 0.2 | air |  |
| 4 | 107.315 | 7.2 | 1.49782 / 82.6 | element 3 |
| 5 | 1107.838 | d5 | air |  |
| 6 | -427.809 | 3.9 | 1.62588 / 35.7 | element 4 |
| 7 | -82.554 | 1.6 | 1.62041 / 60.1 | element 5 |
| 8 | 63.036 | 16.6627 | air |  |
| 9 | -120.975 | 1.5 | 1.5168 / 64.1 | element 6 |
| 10 | 38.555 | 4.5 | 1.80458 / 25.5 | element 7 |
| 11 | 129.984 | 3.5 | air |  |
| 12 | -94.774 | 1.6 | 1.713 / 53.9 | element 8 |
| 13 | 122.725 | d13 | air |  |
| 14 | -496.023 | 4.5 | 1.51835 / 60.3 | element 9 |
| 15 | -57.366 | 0.2 | air |  |
| 16 | 78.171 | 8.5 | 1.56384 / 60.7 | element 10 |
| 17 | -50.04 | 1.7 | 1.75692 / 31.6 | element 11 |
| 18 | -1381.323 | d18 | air |  |
| 19 | 42.137 | 6 | 1.49782 / 82.6 | element 12 |
| 20 | 155.005 | 0.22 | air |  |
| 21 | 32.919 | 6 | 1.53996 / 59.7 | element 13 |
| 22 | 41.016 | 1 | air |  |
| 23 | 39.546 | 3.27 | 1.80458 / 25.5 | element 14 |
| 24 | 27.62 | 21.95 | air |  |
| 25 | 115.322 | 6 | 1.60717 / 40.3 | element 15 |
| 26 | -46.951 | 2.63 | air |  |
| 27 | -33.211 | 3.27 | 1.744 / 45 | element 16 |
| 28 | -139.379 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.9953 | mm | 0.328 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59.4549 | mm | 0.238 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 134.9969 | mm | 0.54 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.4548 | mm | 0.238 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 195.9952 | mm | 0.784 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.4546 | mm | 0.238 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
