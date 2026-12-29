# Zoom lens, 16 elements, 80.94 to 196 mm

- lens: US5579171A/embodiment-3
- source: US5579171A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 80.94 to 196
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens equipped with the image stabilizing
function". It has 16 elements with spherical surfaces only. The focal length is 80.94 to 196 mm. The
table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 24 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 80.94 | not given | not given | 2.6197 | 26.3473 | 17.40616 | 65.984391 |
| 2 | 196 | not given | not given | 42.4205 | 1.9032 | 2.04936 | 65.984457 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.7776 | 3 | 1.80518 / 25.43 | element 1 |
| 2 | 74.319 | 10.3 | 1.49782 / 82.52 | element 2 |
| 3 | -2628.0539 | 0.2 | air |  |
| 4 | 103.0273 | 7.2 | 1.49782 / 82.52 | element 3 |
| 5 | 2353.7795 | d5 | air |  |
| 6 | -661.734 | 3.9 | 1.62588 / 35.7 | element 4 |
| 7 | -73.993 | 1.6 | 1.56384 / 60.69 | element 5 |
| 8 | 48.2142 | 7.1 | air |  |
| 9 | -65.9114 | 1.5 | 1.5168 / 64.1 | element 6 |
| 10 | 52.925 | 4.7 | 1.80458 / 25.5 | element 7 |
| 11 | 500.0781 | 2.5 | air |  |
| 12 | -92.9982 | 1.6 | 1.713 / 53.93 | element 8 |
| 13 | 213.3106 | d13 | air |  |
| 14 | 862.0732 | 4.5 | 1.51835 / 60.23 | element 9 |
| 15 | -67.7278 | 0.2 | air |  |
| 16 | 104.0599 | 7.5 | 1.56384 / 60.69 | element 10 |
| 17 | -52.847 | 1.7 | 1.75692 / 31.62 | element 11 |
| 18 | -545.6405 | d18 | air |  |
| 19 | 50.1843 | 5.8 | 1.49782 / 82.52 | element 12 |
| 20 | 848.3647 | 0.2 | air |  |
| 21 | 43.1565 | 6.4 | 1.48749 / 70.41 | element 13 |
| 22 | 2497.5 | 1.8 | 1.80458 / 25.5 | element 14 |
| 23 | 266.663 | 9.4 | air |  |
| 24 | infinity | 2 | air | stop |
| 25 | 499.7065 | 1.5 | 1.744 / 45 | element 15 |
| 26 | 28.6057 | 16.7 | air |  |
| 27 | 86.0991 | 3.3 | 1.66755 / 41.96 | element 16 |
| 28 | -193.7907 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80.94 | mm | 0.324 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.9844 | mm | 0.264 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 196 | mm | 0.784 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 65.9845 | mm | 0.264 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
