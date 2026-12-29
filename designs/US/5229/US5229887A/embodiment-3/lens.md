# Zoom lens, 9 elements, 36 to 102 mm, f/3.7 to 10.1

- lens: US5229887A/embodiment-3
- source: US5229887A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.7 to 10.1
- half_field_deg: 30.25 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36 to 102 mm at f/3.7 to 10.1, with a half field of
30.25 to 12 degrees. The table gives 3 positions.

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
| 1 | 36 | 3.7 | 30.25 | 15.391 | 3.156654 |
| 2 | 55 | not given | not given | 7.878 | 20.846083 |
| 3 | 102 | 10.1 | 12 | 1.318 | 64.612079 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.454 | 2.3 | 1.60342 / 38.1 | element 1 |
| 2 | 28.074 | 2.9 | air |  |
| 3 | -22.902 | 4 | 1.84042 / 43.3 | element 2 |
| 4 | -3925.728 | 0.2 | air |  |
| 5 | 24.59 | 2.4 | 1.79631 / 40.9 | element 3 |
| 6 | 11.924 | 8.4 | 1.53996 / 59.7 | element 4 |
| 7 | -24.711 | 0.2 | air |  |
| 8 | 29.138 | 1.8 | 1.5168 / 64.1 | element 5 |
| 9 | 134.859 | 1 | air |  |
| 10 | infinity | 1.2 | air | stop |
| 11 | 213.5 | 1.2 | 1.50137 / 56.5 | element 6 |
| 12 | -53.768 | d12 | air |  |
| 13 | -31.571 | 2.5 | 1.79668 / 45.4 | element 7 |
| 14 | -19.283 | 2.5 | air |  |
| 15 | -22.308 | 1.2 | 1.78797 / 47.5 | element 8 |
| 16 | -161.557 | 6 | air |  |
| 17 | -13.533 | 1.2 | 1.62041 / 60.3 | element 9 |
| 18 | -27.908 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.156 | mm | 0.0126 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.846 | mm | 0.0834 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.604 | mm | 0.258 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
