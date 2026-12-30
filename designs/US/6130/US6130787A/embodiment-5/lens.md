# Camera lens, 3 elements, 4.5 mm, f/1.8

- lens: US6130787A/embodiment-5
- source: US6130787A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 1.8
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Optical system and optical module". It
has 3 elements with spherical surfaces only. The focal length is 4.5 mm at f/1.8, with a half field
of 23.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.3757 | 3.7197 | 1.816 / 46.62 | stop |
| 2 | -3.9287 | 2.891 | 1.5927 / 35.3 | element 2 |
| 3 | 2.4461 | 2.7989 | 1.816 / 46.62 | element 3 |
| 4 | infinity | -0.0001854356 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.018 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on or very near the last plane surface, where the patent cements the image sensor.
- The patent says that this lens forms its best image of an object 280 mm away on the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
