# Camera lens, 3 elements, 1 mm, f/2.8

- lens: US3649103A/example-1
- source: US3649103A
- example: Example 1 1 in text.md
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
| 1 | 0.323 | 0.11 | 1.67 / 57.3 | element 1 |
| 2 | 0.68 | 0.057 | air |  |
| 3 | -0.83 | 0.026 | 1.5927 / 35.4 | element 2 |
| 4 | 0.319 | 0.046 | air |  |
| 5 | 0.63 | 0.078 | 1.6935 / 53.4 | element 3 |
| 6 | -0.63 | 0.8136449 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 1 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop stands behind the last surface, close to it. The patent prints no distance.
- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
