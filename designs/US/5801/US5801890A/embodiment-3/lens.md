# Camera lens, 2 elements, 6.28 mm, f/2.8

- lens: US5801890A/embodiment-3
- source: US5801890A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.28
- f_number: 2.8
- half_field_deg: 30.7
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Taking lens system". It has 2
elements with spherical surfaces only. The focal length is 6.28 mm at f/2.8, with a half field of
30.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: 2.2 behind surface 4, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.37 | 9.75 | 1.77621 / 49.6 | element 1 |
| 2 | -10.373 | 0.1 | air |  |
| 3 | 8.521 | 3 | 1.83962 / 43 | element 2 |
| 4 | 144.52 | 4.4 | air |  |
| 5 | infinity | 4.3 | 1.51824 / 64 |  |
| 6 | infinity | 1.526182 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.28 | mm | 0.0251 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 8.76 | mm | 0.035 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the indices for the e line.
- Stop: the text puts it between the second lens and the filter, without a distance. The middle of
  the space is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
