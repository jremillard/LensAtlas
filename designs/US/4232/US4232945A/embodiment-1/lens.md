# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US4232945A/embodiment-1
- source: US4232945A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic camera lens system having a
short total length". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/2.8, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3607 | 0.0454 | 1.804 / 46.6 | element 1 |
| 2 | 0.4748 | 0.0034 | air |  |
| 3 | 0.3488 | 0.068 | 1.72916 / 54.7 | element 2 |
| 4 | 0.8837 | 0.0214 | air |  |
| 5 | -9.4861 | 0.034 | 1.68893 / 31.1 | element 3 |
| 6 | 0.2652 | 0.0611 | air |  |
| 7 | 0.8193 | 0.0997 | 1.72916 / 54.7 | element 4 |
| 8 | -0.3572 | 0.024 | 1.51633 / 64.2 | element 5 |
| 9 | 58.7836 | 0.7302949 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.013 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 5: the table prints 9.4861, claim 2 prints -9.4861. Only the minus sign gives the printed
  power -0.898 of surfaces 4 and 5 and of the lens.
- The calculated focal length is 1.012 instead of 1. The four printed powers phi_1, phi_2, phi_45
  and phi_67 follow from the table to three decimals.
- Aperture and field: the text gives F/2.8 and a full field of 60 degrees for the lenses of this
  invention, not for this table alone.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
