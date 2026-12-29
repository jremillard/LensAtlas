# Endoscope objective, 4 elements, 0.5 mm

- lens: US4984878A/embodiment-5
- source: US4984878A
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.5
- f_number: not given
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Ojective lens for
endoscope". It has 4 elements with spherical surfaces only. The focal length is 0.5 mm, with a half
field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.016 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 45.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.403 | 1.8155 / 44.4 | element 1 |
| 2 | 0.7 | 0.108 | air |  |
| 3 | 1.026 | 0.539 | 1.60342 / 38 | element 2 |
| 4 | infinity | 0.032 | air |  |
| 5 | 2.394 | 0.7 | 1.6968 / 55.6 | element 3 |
| 6 | -0.839 | 0.151 | air |  |
| 7 | 0.886 | 0.714 | 1.6968 / 55.6 | element 4 |
| 8 | -6.829 | 0.192154 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.192 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the second and the third lens.
