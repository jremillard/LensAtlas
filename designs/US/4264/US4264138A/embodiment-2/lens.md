# Camera lens, 5 elements, 1 mm, f/2

- lens: US4264138A/embodiment-2
- source: US4264138A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 5
elements with spherical surfaces only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1085 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5048 | 0.083 | 1.72 / 50.25 | element 1 |
| 2 | 1.1102 | 0.005 | air |  |
| 3 | 0.3907 | 0.089 | 1.7432 / 49.41 | element 2 |
| 4 | 1.0657 | 0.007 | air |  |
| 5 | 1.3235 | 0.053 | 1.6727 / 32.1 | element 3 |
| 6 | 0.2256 | 0.217 | air |  |
| 7 | -0.2079 | 0.037 | 1.78472 / 25.71 | element 4 |
| 8 | -0.27 | 0.002 | air |  |
| 9 | -2.909 | 0.076 | 1.617 / 62.79 | element 5 |
| 10 | -0.3415 | 0.685436 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.687 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the text gives F/2 for the lenses of this invention, not for this table alone.
- Stop: the text says that it is in front of the last two lenses. The middle of the space is taken.
