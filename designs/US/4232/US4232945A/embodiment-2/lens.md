# Camera lens, 5 elements, 1 mm, f/2.8

- lens: US4232945A/embodiment-2
- source: US4232945A
- example: Embodiment 2 in text.md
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
| 1 | 0.3397 | 0.0531 | 1.7725 / 49.6 | element 1 |
| 2 | 0.5065 | 0.0015 | air |  |
| 3 | 0.3567 | 0.0555 | 1.72916 / 54.7 | element 2 |
| 4 | 0.7743 | 0.0209 | air |  |
| 5 | 43.1401 | 0.0252 | 1.6668 / 33 | element 3 |
| 6 | 0.258 | 0.0641 | air |  |
| 7 | 0.9574 | 0.1083 | 1.72916 / 54.7 | element 4 |
| 8 | -0.3942 | 0.0173 | 1.51112 / 60.5 | element 5 |
| 9 | -12.7838 | 0.7214115 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.013 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 0.994 instead of 1; the four printed powers are 0.6 % off in the
  same way. Table and claim agree in every digit.
- Aperture and field: the text gives F/2.8 and a full field of 60 degrees for the lenses of this
  invention, not for this table alone.
- Stop: the patent is about lenses with the stop behind the last surface. Its distance is not
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
