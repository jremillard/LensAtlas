# Zoom lens, 14 elements, 100 to 299.698 mm, f/4.5

- lens: US5272564A/embodiment-5
- source: US5272564A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 299.698
- f_number: 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of internal focusing system". It has 14
elements with spherical surfaces only. The focal length is 100 to 299.698 mm at f/4.5. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | not given | 2.794 | 38.65 | 20.583 | 65.762986 |
| 2 | 199.697 | 4.5 | not given | 41.249 | 19.378 | 1.4 | 65.765757 |
| 3 | 299.698 | 4.5 | not given | 54.068 | 0.106 | 7.854 | 65.763733 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94 | 3 | 1.80454 / 39.6 | element 1 |
| 2 | 84 | 10 | 1.48749 / 70.2 | element 2 |
| 3 | 314396.582 | 10.623 | air |  |
| 4 | 81 | 3 | 1.80454 / 39.6 | element 3 |
| 5 | 53.4 | 11.7 | 1.49782 / 82.6 | element 4 |
| 6 | 730.69 | 2.777 | air |  |
| 7 | 11000 | 3.5 | 1.79631 / 40.9 | element 5 |
| 8 | 309.516 | d8 | air |  |
| 9 | -550 | 2.5 | 1.65844 / 50.8 | element 6 |
| 10 | 44.5 | 12 | air |  |
| 11 | -54.3 | 2.5 | 1.6968 / 55.6 | element 7 |
| 12 | 63 | 3.5 | 1.86074 / 23 | element 8 |
| 13 | -519.766 | d13 | air |  |
| 14 | 138 | 5.8 | 1.5186 / 70.1 | element 9 |
| 15 | -35.1 | 2.8 | 1.80384 / 33.9 | element 10 |
| 16 | -60.258 | d16 | air |  |
| 17 | 54.2 | 5 | 1.49782 / 82.6 | element 11 |
| 18 | -236.034 | 8 | air |  |
| 19 | -520 | 3 | 1.7552 / 27.6 | element 12 |
| 20 | 263.473 | 41 | air |  |
| 21 | 122.5 | 4 | 1.53172 / 49.1 | element 13 |
| 22 | -250 | 4.3 | air |  |
| 23 | -37.8 | 3 | 1.51454 / 54.6 | element 14 |
| 24 | -94.365 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 199.697 | mm | 1 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 299.698 | mm | 1.5 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.761 | mm | 0.263 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 65.761 | mm | 0.263 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.761 | mm | 0.263 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture diaphragm is fixed in front of the fourth lens group, which
  begins with surface 17. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
