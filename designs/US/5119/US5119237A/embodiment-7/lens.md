# Zoom lens, 12 elements, 6.18 to 34.918 mm, f/2 to 3

- lens: US5119237A/embodiment-7
- source: US5119237A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 34.918
- f_number: 2 to 3
- half_field_deg: 25.1 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 6.18 to 34.918 mm at f/2 to 3, with a half field of
25.1 to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d18 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 2 | 25.1 | 1.2 | 19.62 | 7.878 | 1 | 1.453472 |
| 2 | 14.69 | not given | not given | 12.898 | 7.922 | 5.706 | 3.171 | 1.454265 |
| 3 | 34.918 | 3 | 4.7 | 19.82 | 1 | 1.68 | 7.197 | 1.454353 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 56.7851 | 2.4 | 1.60311 / 60.7 | element 2 |
| 3 | -161.4902 | 0.2 | air |  |
| 4 | 29.8795 | 2.5 | 1.72 / 50.25 | element 3 |
| 5 | 198.0057 | d5 | air |  |
| 6 | -143.3755 | 0.8 | 1.834 / 37.16 | element 4 |
| 7 | 10.4625 | 1.64 | air |  |
| 8 | -24.0267 | 0.7 | 1.6968 / 55.52 | element 5 |
| 9 | 9.7268 | 2.6 | 1.84666 / 23.78 | element 6 |
| 10 | -196.20001 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 15.1505 | 2.7 | 1.70154 / 41.21 | element 7 |
| 13 | -31.1033 | 0.15 | air |  |
| 14 | 11.409 | 2.5 | 1.62299 / 58.14 | element 8 |
| 15 | 93.5986 | 0.64 | air |  |
| 16 | -20.8467 | 0.8 | 1.84666 / 23.78 | element 9 |
| 17 | 6.8113 | 4 | 1.70154 / 41.21 | element 10 |
| 18 | -22.5291 | d18 | air |  |
| 19 | 32.614 | 1 | 1.757 / 47.87 | element 11 |
| 20 | 6.3891 | 0.7 | air |  |
| 21 | 15.254 | 2.1 | 1.7552 / 27.51 | element 12 |
| 22 | -33.3263 | 3 | air |  |
| 23 | infinity | 3.5 | 1.54771 / 62.83 |  |
| 24 | infinity | 1 | air |  |
| 25 | infinity | 0.6 | 1.51633 / 64.15 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 14.69 | mm | 0.0588 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 34.918 | mm | 0.14 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 14.577). The
  printed middle focal length is the geometric mean of the two others, not that of the printed
  spaces.
