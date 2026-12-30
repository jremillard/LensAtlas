# Camera lens, 3 elements, 100 mm, f/3.5

- lens: US4787724A/embodiment-2
- source: US4787724A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Triplet type objective with a
diaphragm arranged behind the lens system". It has 3 elements with spherical surfaces only. The
focal length is 100 mm at f/3.5, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- All lengths are given for a focal length of 100.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.888 | 13.36 | 1.781 / 44.55 | element 1 |
| 2 | 76.148 | 1.97 | air |  |
| 3 | -108.471 | 3.42 | 1.584 / 31 | element 2 |
| 4 | 27.718 | 6.7 | air |  |
| 5 | 57.053 | 5.53 | 1.4914 / 57.8 | element 3 |
| 6 | -47.602 | 5.26 | air |  |
| 7 | infinity | 74.29782 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
