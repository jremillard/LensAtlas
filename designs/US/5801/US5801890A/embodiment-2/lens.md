# Camera lens, 2 elements, 6.25 mm, f/2.8

- lens: US5801890A/embodiment-2
- source: US5801890A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.25
- f_number: 2.8
- half_field_deg: 29.8
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Taking lens system". It has 2
elements with spherical surfaces only. The focal length is 6.25 mm at f/2.8, with a half field of
29.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: 1.6 behind surface 4, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.785 | 5 | 1.77621 / 49.6 | element 1 |
| 2 | -6.965 | 0.1 | air |  |
| 3 | 8.142 | 3 | 1.83962 / 43 | element 2 |
| 4 | -105.55 | 3.2 | air |  |
| 5 | infinity | 4.3 | 1.51824 / 64 |  |
| 6 | infinity | 1.541201 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.25 | mm | 0.025 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.57 | mm | 0.0303 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the indices for the e line.
- Stop: the text puts it between the second lens and the filter, without a distance. The middle of
  the space is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
