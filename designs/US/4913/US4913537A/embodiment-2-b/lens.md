# Camera lens, 7 elements, 67.5 mm, f/7.25

- lens: US4913537A/embodiment-2-b
- source: US4913537A
- example: Embodiment 2 (B), in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 67.5
- f_number: 7.25
- half_field_deg: 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system with switchable
auxiliary lens units". It has 7 elements with spherical surfaces only. The focal length is 67.5 mm
at f/7.25, with a half field of 17.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.75 degrees.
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
| 8 | -136.4823 | 2.0476 | 1.5927 / 35.29 | element 4 |
| 9 | -13.9693 | 0.8096 | air |  |
| 10 | -13.1401 | 1.0238 | 1.83481 / 42.72 | element 5 |
| 11 | -74.5892 | 1 | air |  |
| 12 | -136.4823 | 2.0476 | 1.5927 / 35.29 | element 6 |
| 13 | -13.9693 | 0.8096 | air |  |
| 14 | -13.1401 | 1.0238 | 1.83481 / 42.72 | element 7 |
| 15 | -74.5892 | 37.793454 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 67.5 | mm | 0.27 | printed | lens table of Embodiment 2 (B) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
