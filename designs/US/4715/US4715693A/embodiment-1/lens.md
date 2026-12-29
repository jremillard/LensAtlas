# Camera lens, 5 elements, 39.33 mm, f/3.6

- lens: US4715693A/embodiment-1
- source: US4715693A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.33
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Vari-focal photographic lens system of
rear lens group exchange type". It has 5 elements with spherical surfaces only. The focal length is
39.33 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.716 | 3.6 | 1.7725 / 49.66 | element 1 |
| 2 | 30.689 | 1.9 | air |  |
| 3 | -54.826 | 1 | 1.78472 / 25.71 | element 2 |
| 4 | 24.888 | 2.868 | air |  |
| 5 | 28.021 | 3.934 | 1.8061 / 40.95 | element 3 |
| 6 | -48.605 | 4.917 | air |  |
| 7 | -246.227 | 4.25 | 1.883 / 40.76 | element 4 |
| 8 | -21.327 | 0.806 | air |  |
| 9 | -12.182 | 0.853 | 1.59271 / 35.29 | element 5 |
| 10 | -1407.457 | 21.574623 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.33 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
