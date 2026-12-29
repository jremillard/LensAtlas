# Camera lens, 9 elements, 91.6 mm, f/9.84

- lens: US4913537A/embodiment-3-c
- source: US4913537A
- example: Embodiment 3 (C), in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 91.6
- f_number: 9.84
- half_field_deg: 13.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system with switchable
auxiliary lens units". It has 9 elements with spherical surfaces only. The focal length is 91.6 mm
at f/9.84, with a half field of 13.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.6 | 4.61 | 1.734 / 51.49 | element 1 |
| 2 | 27.705 | 0.59 | air |  |
| 3 | -35.292 | 0.8 | 1.68893 / 31.08 | element 2 |
| 4 | 11.277 | 1.54 | air |  |
| 5 | 41.741 | 1.3 | 1.79952 / 42.24 | element 3 |
| 6 | -21.781 | 1.09 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 274.4312 | 0.9463 | 1.79952 / 42.24 | element 4 |
| 9 | 31.2261 | 0.4918 | air |  |
| 10 | 23.6553 | 2.839 | 1.59551 / 39.21 | element 5 |
| 11 | -12.1674 | 0.566 | air |  |
| 12 | -11.5072 | 0.9463 | 1.7859 / 44.18 | element 6 |
| 13 | -586.2819 | 1 | air |  |
| 14 | -121.7253 | 0.8092 | 1.834 / 37.16 | element 7 |
| 15 | 16.6085 | 0.2268 | air |  |
| 16 | 13.8462 | 2.3266 | 1.5927 / 35.29 | element 8 |
| 17 | -11.7545 | 1.1943 | air |  |
| 18 | -10.2069 | 0.8092 | 1.83481 / 42.72 | element 9 |
| 19 | -39.1844 | 46.878567 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 91.6 | mm | 0.366 | printed | lens table of Embodiment 3 (C) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
