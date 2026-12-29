# Camera lens, 8 elements, 85 mm, f/2.85

- lens: US5841590A/embodiment-2
- source: US5841590A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 2.85
- half_field_deg: 21.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Aberration controllable optical system". It has
8 elements with spherical surfaces only. The focal length is 85 mm at f/2.85, with a half field of
21.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.6538 | 5 | 1.716999 / 48.04 | element 1 |
| 2 | -2603.3146 | 0.1 | air |  |
| 3 | 25.1841 | 3.4 | 1.6935 / 53.75 | element 2 |
| 4 | 38.3374 | 1.6 | air |  |
| 5 | 92.2896 | 1.7 | 1.61293 / 36.98 | element 3 |
| 6 | 22.1322 | 5.51671 | air |  |
| 7 | infinity | 4.006 | air | stop |
| 8 | -29.3026 | 1.7 | 1.6727 / 32.17 | element 4 |
| 9 | 196.5217 | 12.5 | 1.713 / 53.89 | element 5 |
| 10 | -39.9515 | 0.1 | air |  |
| 11 | 334.0512 | 3.5 | 1.6968 / 55.6 | element 6 |
| 12 | -73.685 | 1.96096 | air |  |
| 13 | 2514.2791 | 7 | 1.64831 / 33.75 | element 7 |
| 14 | -49.2645 | 2.63421 | air |  |
| 15 | -45.2184 | 2 | 1.79631 / 40.9 | element 8 |
| 16 | 1264.399 | 55.736339 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 55.73839 | mm | 0.223 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 12, 14 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
