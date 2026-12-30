# Camera lens, 4 elements, 100 mm, f/2.86

- lens: US4770508A/master-lens-1
- source: US4770508A
- example: Numerical Example 1 of the Master Lens System in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.86
- half_field_deg: 29.67
- wavelength_um: 0.5876
- reading: AI

## Description

The camera lens to which the converters 1 to 5 of this patent by Canon are attached. It is a Tessar
form with the diaphragm behind the lens. It has 4 elements. The focal length is 100 mm at f/2.86.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.67 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.59 | 10.72 | 1.7725 / 49.6 | element 1 |
| 2 | 109.66 | 3.09 | air |  |
| 3 | -158.8 | 5.27 | 1.72151 / 29.2 | element 2 |
| 4 | 32.75 | 3.55 | air |  |
| 5 | 260.16 | 2.05 | 1.58144 / 40.7 | element 3 |
| 6 | 38.41 | 8.58 | 1.8061 / 40.9 | element 4 |
| 7 | -77.98 | 4.21 | air |  |
| 8 | infinity | 74.51264 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Numerical Example 1 of the Master Lens System in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
