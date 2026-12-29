# Camera lens, 7 elements, 100 mm

- lens: US4145117A/embodiment-7
- source: US4145117A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 37.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus type wide angle lens system".
It has 7 elements with spherical surfaces only. The focal length is 100 mm, with a half field of
37.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 37.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.115 | 7.36 | 1.68893 / 31.1 | element 1 |
| 2 | 430.095 | 0.36 | air |  |
| 3 | 116.311 | 4.29 | 1.62041 / 60.3 | element 2 |
| 4 | 45.104 | 13.74 | air |  |
| 5 | 71.592 | 5.36 | 1.62041 / 60.3 | element 3 |
| 6 | 45.916 | 34.24 | air |  |
| 7 | 100.638 | 32.98 | 1.697 / 48.5 | element 4 |
| 8 | -117.168 | 18.77 | air |  |
| 9 | -102.023 | 3.57 | 1.76182 / 26.6 | element 5 |
| 10 | 142.817 | 5.89 | air |  |
| 11 | -197.402 | 7.86 | 1.62299 / 58.1 | element 6 |
| 12 | -57.312 | 0.36 | air |  |
| 13 | 824.064 | 8.93 | 1.63854 / 55.4 | element 7 |
| 14 | -127.968 | 143.1737 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 143.053 | mm | 0.572 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
