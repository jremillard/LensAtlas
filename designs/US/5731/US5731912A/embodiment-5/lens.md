# Camera lens, 5 elements, 5.26 mm, f/2.8

- lens: US5731912A/embodiment-5
- source: US5731912A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.26
- f_number: 2.8
- half_field_deg: 23.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Photographing lens". It has 5
elements with spherical surfaces only. The focal length is 5.26 mm at f/2.8, with a half field of
23.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.058 | 1.2 | 1.78472 / 25.7 | element 1 |
| 2 | 46.454 | 0.3 | air |  |
| 3 | 3.915 | 0.8 | 1.6516 / 58.5 | element 2 |
| 4 | 2.2 | 3 | air |  |
| 5 | infinity | 1 | air | stop in the patent, stop |
| 6 | -23.713 | 0.9 | 1.72825 / 28.5 | 5 in the patent, element 3 |
| 7 | 2.901 | 2 | 1.6779 / 53.4 | 6 in the patent, element 4 |
| 8 | -5.046 | 0.1 | air | 7 in the patent |
| 9 | 49.13 | 1 | 1.804 / 46.6 | 8 in the patent, element 5 |
| 10 | -8.585 | 3.89 | air | 9 in the patent |
| 11 | infinity | 3.32 | 1.49782 / 66.8 | 10 in the patent |
| 12 | infinity | -0.001195 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.26 | mm | 0.021 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6.11 | mm | 0.0244 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
