# Zoom lens, 13 elements, 135 to 405 mm, f/5.6

- lens: US5272564A/embodiment-9
- source: US5272564A
- example: Table 9 (Ninth Embodiment), in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 135 to 405
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of internal focusing system". It has 13
elements with spherical surfaces only. The focal length is 135 to 405 mm at f/5.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 135 | 5.6 | not given | 7.8 | 60.78 | 33.903 | 84.560989 |
| 2 | 270 | 5.6 | not given | 58.166 | 30.75 | 13.567 | 84.557054 |
| 3 | 405 | 5.6 | not given | 74.955 | 0.72 | 26.808 | 84.549829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142 | 10 | 1.49782 / 82.6 | element 1 |
| 2 | -1659.867 | 25.913 | air |  |
| 3 | 130 | 4 | 1.79631 / 40.9 | element 2 |
| 4 | 80 | 10 | 1.5186 / 70.1 | element 3 |
| 5 | 716.103 | 9.167 | air |  |
| 6 | -580 | 4 | 1.7847 / 26.1 | element 4 |
| 7 | 10405.545 | d7 | air |  |
| 8 | -1000 | 3.38 | 1.67003 / 47.1 | element 5 |
| 9 | 62 | 7 | air |  |
| 10 | -68 | 3.38 | 1.6935 / 53.8 | element 6 |
| 11 | 81 | 4.72 | 1.84666 / 23.8 | element 7 |
| 12 | -451.201 | d12 | air |  |
| 13 | 195 | 6 | 1.5186 / 70.1 | element 8 |
| 14 | -47 | 3.78 | 1.80384 / 33.9 | element 9 |
| 15 | -83.885 | d15 | air |  |
| 16 | 78 | 6.75 | 1.49782 / 82.6 | element 10 |
| 17 | -455.675 | 12.5 | air |  |
| 18 | 260 | 4.05 | 1.7552 / 27.6 | element 11 |
| 19 | 144.217 | 55.35 | air |  |
| 20 | 165.375 | 5.4 | 1.60717 / 40.4 | element 12 |
| 21 | -659.505 | 5.8 | air |  |
| 22 | -53.7 | 4.05 | 1.54814 / 45.9 | element 13 |
| 23 | -106.553 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 135 | mm | 0.54 | printed | lens table of Table 9 (Ninth Embodiment) in text.md |
| f_2 | focal length | position 2 | 270 | mm | 1.08 | printed | lens table of Table 9 (Ninth Embodiment) in text.md |
| f_3 | focal length | position 3 | 405 | mm | 1.62 | printed | lens table of Table 9 (Ninth Embodiment) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture diaphragm is fixed in front of the fourth lens group, which
  begins with surface 16. Its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
