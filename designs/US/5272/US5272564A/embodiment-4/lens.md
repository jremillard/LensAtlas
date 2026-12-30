# Zoom lens, 14 elements, 100 to 300 mm, f/4.5

- lens: US5272564A/embodiment-4
- source: US5272564A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 300
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of internal focusing system". It has 14
elements with spherical surfaces only. The focal length is 100 to 300 mm at f/4.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | not given | 4.191 | 42.079 | 24.134 | 64.601426 |
| 2 | 200 | 4.5 | not given | 44.17 | 23.541 | 2.694 | 64.600772 |
| 3 | 300 | 4.5 | not given | 57.496 | 5.003 | 7.905 | 64.600628 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103 | 11 | 1.48749 / 70.2 | element 1 |
| 2 | -270 | 2 | 1.72 / 50.3 | element 2 |
| 3 | -582.514 | 12.789 | air |  |
| 4 | 79 | 3 | 1.80454 / 39.6 | element 3 |
| 5 | 52.4 | 11.7 | 1.49782 / 82.6 | element 4 |
| 6 | 809.107 | 1.576 | air |  |
| 7 | 5500 | 3.5 | 1.80411 / 46.4 | element 5 |
| 8 | 231.031 | d8 | air |  |
| 9 | -807 | 2.5 | 1.65844 / 50.8 | element 6 |
| 10 | 46 | 9.5 | air |  |
| 11 | -54 | 2.5 | 1.6968 / 55.6 | element 7 |
| 12 | 60 | 3.5 | 1.86074 / 23 | element 8 |
| 13 | -1522.939 | d13 | air |  |
| 14 | 145 | 5.8 | 1.5186 / 70.1 | element 9 |
| 15 | -35.6 | 2.8 | 1.80384 / 33.9 | element 10 |
| 16 | -60.585 | d16 | air |  |
| 17 | 52.4 | 5 | 1.49782 / 82.6 | element 11 |
| 18 | -310.389 | 8 | air |  |
| 19 | -330 | 3 | 1.7552 / 27.6 | element 12 |
| 20 | 409.882 | 44 | air |  |
| 21 | 122.5 | 4 | 1.54814 / 45.9 | element 13 |
| 22 | -257.72 | 4.3 | air |  |
| 23 | -37.8 | 3 | 1.51823 / 59 | element 14 |
| 24 | -95.302 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 64.6 | mm | 0.258 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.6 | mm | 0.258 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 300 | mm | 1.2 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.6 | mm | 0.258 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture diaphragm is fixed in front of the fourth lens group, which
  begins with surface 17. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
