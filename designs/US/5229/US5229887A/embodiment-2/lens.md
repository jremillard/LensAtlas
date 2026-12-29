# Zoom lens, 9 elements, 36 to 102 mm, f/3.6 to 10.1

- lens: US5229887A/embodiment-2
- source: US5229887A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.6 to 10.1
- half_field_deg: 30.65 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36 to 102 mm at f/3.6 to 10.1, with a half field of
30.65 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 30.65 | 16.984 | 2.897874 |
| 2 | 55 | not given | not given | 9.47 | 20.594324 |
| 3 | 102 | 10.1 | 12 | 2.91 | 64.387028 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.467 | 2.3 | 1.60342 / 38.1 | element 1 |
| 2 | 33.563 | 2.9 | air |  |
| 3 | -23.825 | 7.9 | 1.84042 / 43.3 | element 2 |
| 4 | -4198.277 | 0.2 | air |  |
| 5 | 21.724 | 2.4 | 1.79631 / 40.9 | element 3 |
| 6 | 11.409 | 8.4 | 1.53996 / 59.7 | element 4 |
| 7 | -26.896 | 0.2 | air |  |
| 8 | 32.447 | 1.8 | 1.5168 / 64.1 | element 5 |
| 9 | 622.28 | 0.49 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 213.5 | 1.2 | 1.50137 / 56.5 | element 6 |
| 12 | -121.176 | d12 | air |  |
| 13 | -26.605 | 3 | 1.79668 / 45.4 | element 7 |
| 14 | -16.928 | 2.5 | air |  |
| 15 | -18 | 1.4 | 1.78797 / 47.5 | element 8 |
| 16 | -60.783 | 5.3 | air |  |
| 17 | -14.524 | 1.55 | 1.62041 / 60.3 | element 9 |
| 18 | -34.83 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.895 | mm | 0.0116 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.5 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.585 | mm | 0.0823 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.5 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.344 | mm | 0.257 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
