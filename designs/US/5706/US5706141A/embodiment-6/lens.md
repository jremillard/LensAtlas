# Camera lens, 5 elements, 5.26 mm, f/2.8

- lens: US5706141A/embodiment-6
- source: US5706141A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.26
- f_number: 2.8
- half_field_deg: 24.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Photographing lens". It has 5
elements with spherical surfaces only. The focal length is 5.26 mm at f/2.8, with a half field of
24.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.65 | 0.8 | 1.6968 / 55.5 | element 1 |
| 2 | 4.284 | 2.12 | air |  |
| 3 | 34.227 | 1.4 | 1.80518 / 25.4 | element 2 |
| 4 | -9.6 | 2.45 | air |  |
| 5 | infinity | 1.44 | air | stop in the patent, stop |
| 6 | -4.626 | 0.9 | 1.84666 / 23.8 | 5 in the patent, element 3 |
| 7 | 4.626 | 2.45 | 1.72 / 42 | 6 in the patent, element 4 |
| 8 | -4.626 | 0.1 | air | 7 in the patent |
| 9 | 15.243 | 1.47 | 1.83481 / 42.7 | 8 in the patent, element 5 |
| 10 | -15.243 | 4.36 | air | 9 in the patent |
| 11 | infinity | 3.12 | 1.49782 / 66.8 | 10 in the patent |
| 12 | infinity | 1.322527 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.26 | mm | 0.021 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.77 | mm | 0.0311 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
