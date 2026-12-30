# Camera lens, 3 elements, 1 mm, f/2.8

- lens: US3649103A/example-2
- source: US3649103A
- example: Claim 3 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Ricoh Co., Ltd. from the patent "Photographic lens system". It has 3 elements with
spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- All lengths are given for a shortest focal length of 1.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.32 | 0.105 | 1.6779 / 55.5 | element 1 |
| 2 | 0.738 | 0.048 | air |  |
| 3 | -0.967 | 0.024 | 1.5927 / 35.4 | element 2 |
| 4 | 0.32 | 0.057 | air |  |
| 5 | 0.774 | 0.08 | 1.6968 / 55.6 | element 3 |
| 6 | -0.643 | 0.8230042 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Claim 3 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop stands behind the last surface, close to it. The patent prints no distance.
- The patent prints no image distance.
- The numbers stand in claim 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
