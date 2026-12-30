# Camera lens, 3 elements, 100 mm, f/3.6

- lens: US4770508A/master-lens-2
- source: US4770508A
- example: Numerical Example 2 of the Master Lens System in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.6
- half_field_deg: 32.575
- wavelength_um: 0.5876
- reading: AI

## Description

The camera lens to which the converter of example 6 of this patent by Canon is attached. It is a
Tessar form with the diaphragm behind the lens. It has 3 elements. The focal length is 100 mm at
f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.575 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.75 | 10.45 | 1.7725 / 49.6 | element 1 |
| 2 | 95.84 | 2.53 | air |  |
| 3 | -163.49 | 2.94 | 1.69895 / 30.1 | element 2 |
| 4 | 30.22 | 5.68 | air |  |
| 5 | 137.11 | 5.21 | 1.8061 / 40.9 | element 3 |
| 6 | -74.98 | 3.53 | air |  |
| 7 | infinity | 75.88001 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Numerical Example 2 of the Master Lens System in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
