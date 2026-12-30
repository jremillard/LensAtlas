# Camera lens, 4 elements, 6 mm, f/3.5

- lens: US6144493A/embodiment-16
- source: US6144493A
- example: Embodiment 16 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 3.5
- half_field_deg: 20.55
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical low-pass filter and optical
apparatus having the same". It has 4 elements with spherical surfaces only. The focal length is 6 mm
at f/3.5, with a half field of 20.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.56858 | 0.5 | 1.62 / 60.3 | element 1 |
| 2 | -14.32671 | 0.45521 | air |  |
| 3 | -2.67743 | 0.2 | 1.575 / 41.5 | element 2 |
| 4 | 1.95389 | 0.12908 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 28.28168 | 0.2 | 1.569 / 56.3 | element 3 |
| 7 | 1.26838 | 0.7 | 1.62 / 60.3 | element 4 |
| 8 | -2.23688 | 5.148428 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.026 | printed | Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The optical low-pass filter of the patent, a slight waviness on surface 6, is left out.
- The infrared filter in front of the sensor is mentioned in the patent without numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
