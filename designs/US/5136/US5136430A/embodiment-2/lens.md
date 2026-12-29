# Zoom lens, 18 elements, 200 to 599.998 mm, f/5.6

- lens: US5136430A/embodiment-2
- source: US5136430A
- example: Embodiment 2, in text.md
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
- Stop: not given. Use surface 27. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d16 | d21 | d24 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 200 | 5.6 | 6.2 | 4.685 | 75.626 | 9.082 | 113.559667 |
| 2 | 399.999 | 5.6 | not given | 39.573 | 37.776 | 12.045 | 113.554391 |
| 3 | 599.998 | 5.6 | 2 | 50.919 | 1.236 | 37.238 | 113.552255 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 308.948 | 12 | 1.49782 / 82.6 | element 1 |
| 2 | -789.723 | 0.5 | air |  |
| 3 | 138.132 | 5.6 | 1.75692 / 31.7 | element 2 |
| 4 | 94.277 | 20 | 1.49782 / 82.6 | element 3 |
| 5 | 538.815 | 68.438 | air |  |
| 6 | -2329.747 | 3.5 | 1.713 / 54 | element 4 |
| 7 | 163.185 | 5 | air |  |
| 8 | -400.119 | 3.5 | 1.74443 / 49.5 | element 5 |
| 9 | 142.864 | 1.5 | air |  |
| 10 | 147.991 | 6.7 | 1.68893 / 31.1 | element 6 |
| 11 | -903.769 | 26.857 | air |  |
| 12 | 234.078 | 5.5 | 1.62041 / 60.3 | element 7 |
| 13 | -708.172 | 0.2 | air |  |
| 14 | 186.225 | 3.6 | 1.7552 / 27.6 | element 8 |
| 15 | 125.5 | 7.2 | 1.49782 / 82.6 | element 9 |
| 16 | -452.333 | d16 | air |  |
| 17 | 7497.915 | 2.1 | 1.6516 / 58.5 | element 10 |
| 18 | 70.701 | 5 | air |  |
| 19 | -75.634 | 2.3 | 1.713 / 54 | element 11 |
| 20 | 65 | 4 | 1.86074 / 23 | element 12 |
| 21 | 332.191 | d21 | air |  |
| 22 | 182.524 | 7.2 | 1.61272 / 58.6 | element 13 |
| 23 | -50.2 | 2.4 | 1.75692 / 31.7 | element 14 |
| 24 | -130.192 | d24 | air |  |
| 25 | 67.354 | 4.6 | 1.49782 / 82.6 | element 15 |
| 26 | 130.346 | 52.4 | air |  |
| 27 | 120 | 4.7 | 1.54739 / 53.6 | element 16 |
| 28 | -132.3 | 14.8 | air |  |
| 29 | -59.6 | 1.8 | 1.79668 / 45.4 | element 17 |
| 30 | 100 | 5.5 | 1.51454 / 54.6 | element 18 |
| 31 | -79.756 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.8 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 113.56 | mm | 0.454 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 399.999 | mm | 1.6 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 113.56 | mm | 0.454 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 599.998 | mm | 2.4 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 113.56 | mm | 0.454 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies in the sixth lens group, close to the image. It does not
  say at what distance, so surface 27 next to it is used.
