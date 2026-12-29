# Zoom lens, 9 elements, 36 to 102 mm, f/3.7 to 10.2

- lens: US5229887A/embodiment-4
- source: US5229887A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.7 to 10.2
- half_field_deg: 31 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36 to 102 mm at f/3.7 to 10.2, with a half field of 31
to 12 degrees. The table gives 3 positions.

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
| 1 | 36 | 3.7 | 31 | 16.066 | 4.397366 |
| 2 | 55 | not given | not given | 8.552 | 22.088359 |
| 3 | 102 | 10.2 | 12 | 1.992 | 65.84843 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.34 | 2.5 | 1.62041 / 60.3 | element 1 |
| 2 | 39.977 | 2.8 | air |  |
| 3 | -24.269 | 8.1 | 1.80218 / 44.7 | element 2 |
| 4 | -5000 | 0.2 | air |  |
| 5 | 30.712 | 2.5 | 1.79631 / 40.9 | element 3 |
| 6 | 11.939 | 8.1 | 1.6172 / 54 | element 4 |
| 7 | -67.221 | 0.3 | air |  |
| 8 | 43.816 | 2.25 | 1.5186 / 70.1 | element 5 |
| 9 | -34.679 | 1.44 | air |  |
| 10 | infinity | 0.6 | air | stop |
| 11 | 213.5 | 1.2 | 1.67003 / 47.1 | element 6 |
| 12 | -200.174 | d12 | air |  |
| 13 | -49.391 | 3 | 1.80384 / 33.9 | element 7 |
| 14 | -21.897 | 1.5 | air |  |
| 15 | -27.898 | 1.2 | 1.78797 / 47.5 | element 8 |
| 16 | -2575.489 | 5.8 | air |  |
| 17 | -14.526 | 1.2 | 1.79631 / 40.9 | element 9 |
| 18 | -32.852 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.5 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.397 | mm | 0.0176 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.5 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.086 | mm | 0.0883 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.5 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.845 | mm | 0.263 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
