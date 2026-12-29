# Camera lens, 10 elements, 36.041 mm, f/3.6

- lens: US4911539A/embodiment-14
- source: US4911539A
- example: Embodiment 14, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.041
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Micro zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.041 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.8 | 2.95 | 1.53172 / 49.1 | element 1 |
| 2 | 44.238 | 1.4 | air |  |
| 3 | -25.399 | 1.5 | 1.80411 / 46.4 | element 2 |
| 4 | 135.109 | 1.2 | air |  |
| 5 | -15.682 | 2 | 1.60342 / 38.1 | element 3 |
| 6 | -21.045 | 0.2 | air |  |
| 7 | 110.078 | 3 | 1.80384 / 33.9 | element 4 |
| 8 | -40.019 | 0.2 | air |  |
| 9 | 38.982 | 4 | 1.51823 / 59 | element 5 |
| 10 | -10.289 | 1 | 1.86074 / 23 | element 6 |
| 11 | -17.201 | 2.56 | air |  |
| 12 | -87.498 | 1.2 | 1.7552 / 27.6 | element 7 |
| 13 | -44.78 | 10.2852 | air |  |
| 14 | -39.678 | 2.7 | 1.79504 / 28.6 | element 8 |
| 15 | -14.835 | 1.66 | air |  |
| 16 | -12.767 | 1.4 | 1.878 / 38.2 | element 9 |
| 17 | -46.252 | 1.9 | air |  |
| 18 | -17.23 | 1.3 | 1.80411 / 46.4 | element 10 |
| 19 | -44.431 | 10.113323 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.0406 | mm | 0.144 | printed | lens table of Embodiment 14 in text.md |
| bf | paraxial focus from the last surface of the table |  | 10.0917 | mm | 0.0404 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 13 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
