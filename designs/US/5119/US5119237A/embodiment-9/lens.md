# Zoom lens, 10 elements, 6.18 to 34.919 mm, f/2 to 3.5

- lens: US5119237A/embodiment-9
- source: US5119237A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 34.919
- f_number: 2 to 3.5
- half_field_deg: 25.1 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements with
spherical surfaces only. The focal length is 6.18 to 34.919 mm at f/2 to 3.5, with a half field of
25.1 to 4.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d15 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 2 | 25.1 | 1 | 17.753 | 11.661 | 1 | 1.373807 |
| 2 | 14.69 | not given | not given | 11.168 | 7.585 | 7.626 | 5.035 | 1.373785 |
| 3 | 34.919 | 3.5 | 4.7 | 17.753 | 1 | 1.5 | 11.161 | 1.373893 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.798 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 18.4494 | 0.12 | air |  |
| 3 | 19.1669 | 3.7 | 1.72916 / 54.68 | element 2 |
| 4 | 129.3407 | d4 | air |  |
| 5 | 74.982 | 0.9 | 1.834 / 37.16 | element 3 |
| 6 | 7.9166 | 2.69 | air |  |
| 7 | -13.544 | 0.8 | 1.62606 / 39.21 | element 4 |
| 8 | 9.8227 | 3.2 | 1.80518 / 25.43 | element 5 |
| 9 | -27.6825 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 14.8485 | 2.6 | 1.7859 / 44.18 | element 6 |
| 12 | -59.1678 | 0.15 | air |  |
| 13 | 15.8224 | 3.8 | 1.60311 / 60.7 | element 7 |
| 14 | -11.586 | 0.8 | 1.84666 / 23.78 | element 8 |
| 15 | 20.6356 | d15 | air |  |
| 16 | 12.4862 | 1 | 1.68893 / 31.08 | element 9 |
| 17 | 7.3928 | 0.72 | air |  |
| 18 | 14.0765 | 2.3 | 1.80518 / 25.43 | element 10 |
| 19 | -66.8817 | 4.525 | air |  |
| 20 | infinity | 3.5 | 1.54771 / 62.83 |  |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 14.69 | mm | 0.0588 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 34.919 | mm | 0.14 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 14.5304). The
  printed middle focal length is the geometric mean of the two others, not that of the printed
  spaces.
