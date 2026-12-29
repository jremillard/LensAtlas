# Zoom lens, 10 elements, 52.9 to 80.1 mm

- lens: US4303311A/embodiment-1
- source: US4303311A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.9 to 80.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Short distance zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 52.9 to 80.1 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d8 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 52.9 | not given | not given | 403.8934 | 34.6194 | 29.5067 | 38.7 |
| 2 | 65.3 | not given | not given | 403.8934 | 20.15 | 10.9499 | 71.7 |
| 3 | 80.1 | not given | not given | 403.8934 | 4.9468 | 10.0795 | 87.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.985 | 10.2 | 1.68893 / 31.1 | element 1 |
| 2 | -363.927 | 0.9 | air |  |
| 3 | -599.068 | 1.9 | 1.52944 / 51.8 | element 2 |
| 4 | 38.325 | 8.5 | air |  |
| 5 | 808.067 | 1.9 | 1.74443 / 49.4 | element 3 |
| 6 | 36.093 | 7.5 | air |  |
| 7 | 42 | 4.9 | 1.6223 / 53.1 | element 4 |
| 8 | 166.523 | d8 | air |  |
| 9 | 50.478 | 2.85 | 1.50032 / 81.9 | element 5 |
| 10 | -104.125 | 0.1 | air |  |
| 11 | 23.244 | 3.7 | 1.50032 / 81.9 | element 6 |
| 12 | 117.891 | 4.89 | air |  |
| 13 | -54.464 | 1.9 | 1.67163 / 38.8 | element 7 |
| 14 | 24.276 | 6 | air |  |
| 15 | 586.998 | 6.1 | 1.63854 / 55.5 | element 8 |
| 16 | -28.238 | d16 | air |  |
| 17 | -75 | 1.5 | 1.5168 / 64.2 | element 9 |
| 18 | -217 | 3 | 1.6727 / 32.2 | element 10 |
| 19 | -132.064 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.9 | mm | 0.212 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 65.3 | mm | 0.261 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 80.1 | mm | 0.32 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- The magnification from -1/8 to -1/5 and the F-number from 5.6 to 8.4 along the zoom range, for
  both examples. The end that belongs to each is not said; -1/8 fits the first position.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed Bf is the distance to the image of the near object, d0 = 403.8934 in front of surface
  1.
