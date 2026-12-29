# Zoom lens, 9 elements, 3.12 to 7.93 mm, f/1.8

- lens: US6396642B2/embodiment-2
- source: US6396642B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.12 to 7.93
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle zoom lens". It has 9
elements with spherical surfaces only. The focal length is 3.12 to 7.93 mm at f/1.8. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d21 |
|---|---|---|---|---|---|---|
| 1 | 3.12 | 1.8 | not given | 17.12 | 0.96 | 7.002391 |
| 2 | 4.97 | not given | not given | 8.26 | 8.6 | 6.996634 |
| 3 | 7.93 | 1.8 | not given | 2.64 | 20.81 | 7.000649 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.42 | 1 | 1.755 / 52.3 | element 1 |
| 2 | 11.64 | 4.67 | air |  |
| 3 | 162.05 | 1 | 1.755 / 52.3 | element 2 |
| 4 | 15.07 | d4 | air |  |
| 5 | -250.26 | 2.26 | 1.84666 / 23.8 | element 3 |
| 6 | -18.7 | 2.34 | air |  |
| 7 | -7.62 | 1.82 | 1.834 / 37.2 | element 4 |
| 8 | 47.63 | 0.4 | air |  |
| 9 | 3407.97 | 4.23 | 1.755 / 52.3 | element 5 |
| 10 | -12.52 | 0.1 | air |  |
| 11 | 54.92 | 4.33 | 1.62041 / 60.3 | element 6 |
| 12 | -15.13 | d12 | air |  |
| 13 | infinity | 4.83 | air | stop |
| 14 | -13.07 | 0.8 | 1.84666 / 23.8 | element 7 |
| 15 | 15.69 | 0.65 | air |  |
| 16 | 22.48 | 2.68 | 1.816 / 46.6 | element 8 |
| 17 | -13.7 | 0.1 | air |  |
| 18 | 12.93 | 3.61 | 1.755 / 52.3 | element 9 |
| 19 | -294.01 | 0 | air |  |
| 20 | infinity | 5 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.12 | mm | 0.0125 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.98 | mm | 0.0279 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 4.97 | mm | 0.0199 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.98 | mm | 0.0279 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 7.93 | mm | 0.0317 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 6.98 | mm | 0.0279 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
