# Camera lens, 5 elements, 100 mm, f/3.5

- lens: US4576448A/embodiment-11
- source: US4576448A
- example: Embodiment 11 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system for compact
cameras". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with
a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 3.81665 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.2931 | 11.6694 | 1.883 / 40.76 | element 1 |
| 2 | 73.2932 | 4.8627 | air |  |
| 3 | -161.247 | 3.4488 | 1.84666 / 23.88 | element 2 |
| 4 | 36.8066 | 2.5549 | air |  |
| 5 | 42.2447 | 9.373 | 1.72047 / 34.72 | element 3 |
| 6 | -216.8284 | 7.6333 | air |  |
| 7 | 88.4469 | 20.304 | 1.66446 / 35.71 | element 4 |
| 8 | -47.4593 | 5.3801 | air |  |
| 9 | -29.5908 | 7.5891 | 1.834 / 37.16 | element 5 |
| 10 | -193.4414 | 40.62209 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives a focal length of 100.32 mm.
- Stop: the text says that it is in front of the thick fourth lens. The middle of the space is
  taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
