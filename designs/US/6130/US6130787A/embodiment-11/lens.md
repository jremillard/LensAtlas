# Camera lens, 2 elements, 4 mm, f/2.8

- lens: US6130787A/embodiment-11
- source: US6130787A
- example: Embodiment 11 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 2.8
- half_field_deg: 26.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Optical system and optical module". It
has 2 elements with spherical surfaces only. The focal length is 4 mm at f/2.8, with a half field of
26.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4816 | 2.2701 | 1.62041 / 60.29 | element 1 |
| 2 | infinity | 4 | 1.51633 / 64.14 | stop |
| 3 | infinity | -0.03895441 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on or very near the last plane surface, where the patent cements the image sensor.
- r1 is printed as 2.4186. Used here: 2.4816 (two digits exchanged). With it the focal length is
  4.000 mm as printed, and the image lies 0.04 mm in front of the last surface. With the printed
  number it is 3.898 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
