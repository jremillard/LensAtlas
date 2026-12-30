# Camera lens, 3 elements, 100 mm, f/5.8

- lens: US5754347A/embodiment-1
- source: US5754347A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.8
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 3
elements with spherical surfaces only. The focal length is 100 mm at f/5.8, with a half field of
33.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- All lengths are given for a focal length of 100.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.1244 | 9.1952 | 1.49241 / 57.66 | element 1 |
| 2 | 47.1709 | 1.978 | air |  |
| 3 | -87.9362 | 3.0431 | 1.58362 / 30.37 | element 2 |
| 4 | 20.2106 | 2.7388 | air |  |
| 5 | 35.5005 | 4.7777 | 1.58362 / 30.37 | element 3 |
| 6 | -52.8581 | 0.6086 | air |  |
| 7 | infinity | 82.56001 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| f3_over_f | focal length of element 3 divided by that of the lens |  | 0.37 |  | 0.006 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
