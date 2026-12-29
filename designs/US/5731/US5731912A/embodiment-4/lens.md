# Camera lens, 5 elements, 5.22 mm, f/2.8

- lens: US5731912A/embodiment-4
- source: US5731912A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.22
- f_number: 2.8
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Photographing lens". It has 5
elements with spherical surfaces only. The focal length is 5.22 mm at f/2.8, with a half field of 24
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.763 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | -358.102 | 0.1 | air |  |
| 3 | 22.835 | 0.7 | 1.7725 / 49.6 | element 2 |
| 4 | 3 | 5 | air |  |
| 5 | infinity | 2.54 | air | stop in the patent, stop |
| 6 | 7.026 | 0.9 | 1.80518 / 25.4 | 5 in the patent, element 3 |
| 7 | 3.123 | 2 | 1.56883 / 56.3 | 6 in the patent, element 4 |
| 8 | -6.834 | 0.1 | air | 7 in the patent |
| 9 | -19.285 | 1 | 1.6516 / 58.5 | 8 in the patent, element 5 |
| 10 | -8.04 | 7.34 | air | 9 in the patent |
| 11 | infinity | 3.32 | 1.49782 / 66.8 | 10 in the patent |
| 12 | infinity | -0.002957 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.22 | mm | 0.0209 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.56 | mm | 0.0382 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
