# Camera lens, 3 elements, 31.57 mm, f/6.7

- lens: US6069751A/numerical-example-3
- source: US6069751A
- example: Numerical Example 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.57
- f_number: 6.7
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Photographic lens and photographing
apparatus having the same". It has 3 elements with spherical surfaces only. The focal length is
31.57 mm at f/6.7, with a half field of 34.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.394 | 3.41 | 1.49171 / 57.4 | element 1 |
| 2 | 18.227 | 0.9 | air |  |
| 3 | -16.706 | 1 | 1.58306 / 30.2 | element 2 |
| 4 | 10.788 | 0.72 | air |  |
| 5 | 26.029 | 1.04 | 1.834 / 37.2 | element 3 |
| 6 | -16.793 | 1.15 | air |  |
| 7 | infinity | 26.1645 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.57 | mm | 0.126 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop stands behind the lens (surface 7, printed with radius 0).
- The table was read by an AI from the text of the patent and traced before it was taken.
