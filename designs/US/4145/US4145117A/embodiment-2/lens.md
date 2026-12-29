# Camera lens, 7 elements, 100 mm

- lens: US4145117A/embodiment-2
- source: US4145117A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 37.65
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Retrofocus type wide angle lens system".
It has 7 elements with spherical surfaces only. The focal length is 100 mm, with a half field of
37.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 37.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.816 | 15.18 | 1.66998 / 39.3 | element 1 |
| 2 | 167.669 | 0.54 | air |  |
| 3 | 98.884 | 4.26 | 1.62299 / 58.1 | element 2 |
| 4 | 38.876 | 18.25 | air |  |
| 5 | 110.985 | 4.46 | 1.58913 / 61.1 | element 3 |
| 6 | 44.404 | 16.14 | air |  |
| 7 | 81.144 | 44.29 | 1.6935 / 50.8 | element 4 |
| 8 | -86.546 | 10.65 | air |  |
| 9 | -86.496 | 7.38 | 1.78472 / 25.7 | element 5 |
| 10 | 182.55 | 6.61 | air |  |
| 11 | -113.424 | 8.57 | 1.65844 / 50.9 | element 6 |
| 12 | -52.363 | 0.36 | air |  |
| 13 | 653.024 | 8.93 | 1.62299 / 58.1 | element 7 |
| 14 | -109.442 | 133.969646 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 133.968 | mm | 0.536 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
