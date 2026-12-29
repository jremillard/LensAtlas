# Camera lens, 5 elements, 5.22 mm, f/2.8

- lens: US5706141A/embodiment-2
- source: US5706141A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.22
- f_number: 2.8
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Photographing lens". It has 5
elements with spherical surfaces only. The focal length is 5.22 mm at f/2.8, with a half field of
24.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3 | 0.8 | 1.65844 / 50.9 | element 1 |
| 2 | 3.12 | 1.85 | air |  |
| 3 | 47.807 | 1.3 | 1.80518 / 25.4 | element 2 |
| 4 | -6.818 | 1 | air |  |
| 5 | infinity | 1.59 | air | stop in the patent, stop |
| 6 | -4.357 | 0.8 | 1.80518 / 25.4 | 5 in the patent, element 3 |
| 7 | 4.483 | 2 | 1.6393 / 44.9 | 6 in the patent, element 4 |
| 8 | -3.894 | 0.1 | air | 7 in the patent |
| 9 | 23.354 | 1.1 | 1.6968 / 55.5 | 8 in the patent, element 5 |
| 10 | -9.26 | 6.33 | air | 9 in the patent |
| 11 | infinity | 3.32 | 1.49782 / 66.8 | 10 in the patent |
| 12 | infinity | -0.005403 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.22 | mm | 0.0209 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 8.55 | mm | 0.0342 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
