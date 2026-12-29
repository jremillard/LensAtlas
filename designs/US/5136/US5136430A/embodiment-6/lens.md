# Zoom lens, 19 elements, 200 to 599.998 mm, f/5.6

- lens: US5136430A/embodiment-6
- source: US5136430A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 19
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
19 elements with spherical surfaces only. The focal length is 200 to 599.998 mm at f/5.6, with a
half field of 6.2 to 2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 26.2 behind surface 26, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d15 | d21 | d24 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 200 | 5.6 | 6.2 | 2.561 | 74.751 | 1.437 | 119.876525 |
| 2 | 399.999 | 5.6 | not given | 37.449 | 36.901 | 4.4 | 118.996316 |
| 3 | 599.998 | 5.6 | 2 | 48.795 | 0.361 | 29.593 | 117.551297 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 290.868 | 12 | 1.49782 / 82.6 | element 1 |
| 2 | -774.673 | 0.5 | air |  |
| 3 | 135.585 | 5.6 | 1.75692 / 31.7 | element 2 |
| 4 | 92 | 20 | 1.49782 / 82.6 | element 3 |
| 5 | 455.551 | 57.607 | air |  |
| 6 | -11562.773 | 3.5 | 1.5168 / 64.1 | element 4 |
| 7 | 135 | 6 | 1.71736 / 29.5 | element 5 |
| 8 | 206.39 | 5 | air |  |
| 9 | -1945.925 | 3.5 | 1.60311 / 60.7 | element 6 |
| 10 | 155.393 | 38.752 | air |  |
| 11 | 220 | 5.5 | 1.5168 / 64.1 | element 7 |
| 12 | -336.868 | 0.2 | air |  |
| 13 | 190.649 | 3.6 | 1.80458 / 25.5 | element 8 |
| 14 | 138 | 7.2 | 1.5168 / 64.1 | element 9 |
| 15 | -841.391 | d15 | air |  |
| 16 | 965.857 | 3.5 | 1.7552 / 27.6 | element 10 |
| 17 | -115 | 2 | 1.67003 / 47.1 | element 11 |
| 18 | 63.514 | 5 | air |  |
| 19 | -66.729 | 2.3 | 1.744 / 45.1 | element 12 |
| 20 | 74 | 4 | 1.86074 / 23 | element 13 |
| 21 | 1917.11 | d21 | air |  |
| 22 | 145 | 7.2 | 1.48749 / 70.2 | element 14 |
| 23 | -50 | 2.4 | 1.75692 / 31.7 | element 15 |
| 24 | -91.173 | d24 | air |  |
| 25 | 63 | 4.6 | 1.49782 / 82.6 | element 16 |
| 26 | 101.589 | 52.4 | air |  |
| 27 | 117 | 4.7 | 1.60729 / 59.6 | element 17 |
| 28 | -169.393 | 14.8 | air |  |
| 29 | -67.051 | 1.8 | 1.80454 / 39.6 | element 18 |
| 30 | 61.641 | 5.5 | 1.62606 / 39.2 | element 19 |
| 31 | -104.489 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 120.17 | mm | 0.481 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 399.999 | mm | 1.6 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 120.17 | mm | 0.481 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 599.998 | mm | 2.4 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 120.17 | mm | 0.481 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the first two lenses of the sixth lens group, so between
  surfaces 26 and 27, without a distance. The middle of the space is taken.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 118.996),
  `f_3` (calculated 594.762), `bf_3` (calculated 117.551). A radius of 222.0 instead of 220.000 for
  surface 11 would give all printed values, so that number is probably misprinted.
