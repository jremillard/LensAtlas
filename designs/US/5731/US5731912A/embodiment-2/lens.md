# Camera lens, 5 elements, 5.24 mm, f/2.8

- lens: US5731912A/embodiment-2
- source: US5731912A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.24
- f_number: 2.8
- half_field_deg: 23.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Photographing lens". It has 5
elements with spherical surfaces only. The focal length is 5.24 mm at f/2.8, with a half field of
23.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.008 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | 46.311 | 0.1 | air |  |
| 3 | 9.79 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 2.5 | 3.75 | air |  |
| 5 | infinity | 2.18 | air | stop in the patent, stop |
| 6 | 13.677 | 0.9 | 1.80518 / 25.4 | 5 in the patent, element 3 |
| 7 | 4.1 | 2 | 1.56883 / 56.3 | 6 in the patent, element 4 |
| 8 | -5.175 | 0.1 | air | 7 in the patent |
| 9 | 91.64 | 1 | 1.6516 / 58.5 | 8 in the patent, element 5 |
| 10 | -10.447 | 6.67 | air | 9 in the patent |
| 11 | infinity | 3.32 | 1.49782 / 66.8 | 10 in the patent |
| 12 | infinity | -0.000792 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.24 | mm | 0.021 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 8.89 | mm | 0.0356 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
