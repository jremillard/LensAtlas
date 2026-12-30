# Zoom projection lens, 15 elements, 1 to 1.8 mm, f/3.61

- lens: US7359126B2/embodiment-2
- source: US7359126B2
- example: Embodiment 2, in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 1 to 1.8
- f_number: 2.5 to 3.61
- half_field_deg: 30.8 to 18.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Projection zoom lens and projection
display device which uses same". It has 15 elements with spherical surfaces only. The focal length
is 1 to 1.8 mm at f/2.5 to 3.61, with a half field of 30.8 to 18.2 degrees. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d16 | d19 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.5 | 30.8 | 0.7926 | 0.964 | 1.1542 | 0.0213 | 0.0213 | 0.002675 |
| 2 | 1.215 | not given | not given | 0.7016 | 0.3828 | 1.1378 | 0.3779 | 0.3533 | 0.002698 |
| 3 | 1.48 | not given | not given | 0.5806 | 0.0531 | 0.9389 | 0.9385 | 0.4423 | 0.003288 |
| 4 | 1.8 | 3.61 | 18.2 | 0.3894 | 0.1011 | 0.5166 | 1.7511 | 0.1952 | 0.003766 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9084 | 0.4547 | 1.48749 / 70.2 | element 1 |
| 2 | 24.3227 | 0.0108 | air |  |
| 3 | 1.8843 | 0.0998 | 1.6516 / 58.5 | element 2 |
| 4 | 1.1391 | 0.3231 | air |  |
| 5 | 3.1828 | 0.0836 | 1.6779 / 55.3 | element 3 |
| 6 | 1.5195 | 0.3542 | air |  |
| 7 | -2.7788 | 0.0728 | 1.80809 / 22.8 | element 4 |
| 8 | 2.7788 | d8 | air |  |
| 9 | -5.4125 | 0.0809 | 1.788 / 47.4 | element 5 |
| 10 | 5.4125 | 0.3663 | 1.68893 / 31.1 | element 6 |
| 11 | -2.0089 | d11 | air |  |
| 12 | 2.101 | 0.2282 | 1.62004 / 36.3 | element 7 |
| 13 | 149.0993 | 0.0108 | air |  |
| 14 | 1.6828 | 0.062 | 1.43875 / 95 | element 8 |
| 15 | 1.2054 | 0.874 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 5.1273 | 0.2369 | 1.43875 / 95 | element 9 |
| 18 | -1.2416 | 0.0809 | 1.60562 / 43.7 | element 10 |
| 19 | -1.7591 | d19 | air |  |
| 20 | 1.8161 | 0.0512 | 1.8061 / 33.3 | element 11 |
| 21 | 1.3077 | 0.2401 | air |  |
| 22 | -1.0072 | 0.0863 | 1.804 / 46.6 | element 12 |
| 23 | 3.1439 | 0.3611 | 1.43875 / 95 | element 13 |
| 24 | -1.2926 | 0.0431 | air |  |
| 25 | 9.0998 | 0.4525 | 1.497 / 81.6 | element 14 |
| 26 | -1.4281 | d26 | air |  |
| 27 | 2.5198 | 0.3002 | 1.43875 / 95 | element 15 |
| 28 | -10.0867 | 1.2732 | air |  |
| 29 | infinity | 1.5268 | 1.51633 / 64.1 |  |
| 30 | infinity | 0.6474 | 1.835 / 43 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.215 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 1.48 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 1.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 2.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- F-numbers and half fields are from the text about the aberration plots. It gives those of the two
  ends of the zoom range only.
