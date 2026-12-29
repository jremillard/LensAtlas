# Zoom lens, 11 elements, 28.87 to 80.84 mm, f/3.6 to 7.34

- lens: US5867325A/embodiment-4
- source: US5867325A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.87 to 80.84
- f_number: 3.6 to 7.34
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens ranging to wide angles". It has 11
elements with spherical surfaces only. The focal length is 28.87 to 80.84 mm at f/3.6 to 7.34, with
a half field of 37.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 28.87 | 3.6 | 37.5 | 13.42 | 9.181 | 9.333458 |
| 2 | 44.91 | 4.43 | not given | 6.6257 | 6.6263 | 20.981278 |
| 3 | 80.84 | 7.34 | not given | 1.2832 | 3.8495 | 47.243107 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -82.7365 | 1.412 | 1.77279 / 49.45 | element 1 |
| 2 | 18.1947 | 3.85 | air |  |
| 3 | 21.8527 | 3.08 | 1.7552 / 27.61 | element 2 |
| 4 | 71.7324 | d4 | air |  |
| 5 | 31.5772 | 3.85 | 1.5168 / 64.1 | element 3 |
| 6 | -21.3396 | 1.283 | 1.80458 / 25.5 | element 4 |
| 7 | -32.8561 | 2.566 | air |  |
| 8 | 13.1157 | 2.823 | 1.5168 / 64.1 | element 5 |
| 9 | 34.9292 | 1.283 | air |  |
| 10 | -49.1259 | 1.283 | 1.84042 / 43.35 | element 6 |
| 11 | 11.6852 | 3.465 | 1.5186 / 69.98 | element 7 |
| 12 | -104.8487 | 0.257 | air |  |
| 13 | 30.9481 | 2.951 | 1.5168 / 64.1 | element 8 |
| 14 | -30.3113 | 0.642 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | -52.5153 | 3.208 | 1.72825 / 28.34 | element 9 |
| 17 | -16.4585 | 1.283 | air |  |
| 18 | -14.7819 | 1.283 | 1.79668 / 45.37 | element 10 |
| 19 | -29.1527 | 3.336 | air |  |
| 20 | -12.3545 | 1.54 | 1.77279 / 49.45 | element 11 |
| 21 | -55.9648 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.87 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.334 | mm | 0.0373 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 44.91 | mm | 0.18 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.9825 | mm | 0.0839 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 80.84 | mm | 0.323 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 47.2478 | mm | 0.189 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
