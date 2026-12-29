# Camera lens, 5 elements, 1 mm, f/4.5

- lens: US3966307A/embodiment-2
- source: US3966307A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Telephoto lens system". It has 5
elements with spherical surfaces only. The focal length is 1 mm at f/4.5.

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
| 1 | 0.3224 | 0.0208 | 1.48749 / 70.2 | element 1 |
| 2 | 1.3884 | 0.0105 | air |  |
| 3 | -0.9223 | 0.011 | 1.74 / 28.3 | element 2 |
| 4 | 2.6366 | 0.002 | air |  |
| 5 | 0.3329 | 0.023 | 1.51821 / 65 | element 3 |
| 6 | infinity | 0.3625 | air |  |
| 7 | -0.1406 | 0.01 | 1.49782 / 66.8 | element 4 |
| 8 | infinity | 0.014 | air |  |
| 9 | 0.7064 | 0.025 | 1.57309 / 42.6 | element 5 |
| 10 | -0.5568 | 0.332573 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.3329 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
