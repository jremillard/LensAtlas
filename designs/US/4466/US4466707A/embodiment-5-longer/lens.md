# Camera lens with exchangeable component, 9 elements, 58.5 mm, f/3.5

- lens: US4466707A/embodiment-5-longer
- source: US4466707A
- example: Fifth Embodiment in text.md
- type: camera lens with exchangeable component
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58.5
- f_number: 3.5
- half_field_deg: 20.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with exchangeable component by Canon Kabushiki Kaisha from the patent "Variable
magnification lens system". It has 9 elements with spherical surfaces only. The focal length is 58.5
mm at f/3.5, with a half field of 20.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.046 | 1.3 | 1.80518 / 25.4 | element 1 |
| 2 | 19.417 | 2.886 | 1.60311 / 60.7 | element 2 |
| 3 | 32.107 | 0.15 | air |  |
| 4 | 15.894 | 4.313 | 1.6968 / 55.5 | element 3 |
| 5 | 47.193 | 11.661 | air |  |
| 6 | -29.531 | 2 | 1.54869 / 45.6 | element 4 |
| 7 | -9.021 | 0.8 | 1.6968 / 55.5 | element 5 |
| 8 | 41.549 | 2.2 | air |  |
| 9 | 45.049 | 1.3 | 1.5927 / 35.3 | element 6 |
| 10 | 20.708 | 2.993 | 1.7725 / 49.6 | element 7 |
| 11 | -38.312 | 6.398 | air |  |
| 12 | -10.567 | 1.7 | 1.59551 / 39.2 | element 8 |
| 13 | -13.554 | 0.15 | air |  |
| 14 | 62.783 | 3 | 1.6968 / 55.5 | element 9 |
| 15 | 66.311 | 18.34138 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.5 | mm | 0.234 | printed | Fifth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length changes by putting in another negative component and moving the front component.
  This file is the longer setting, with component 2-2; the other setting is in embodiment-5-shorter.
  The image stays at the same distance from the last lens.
- The text gives the diaphragm only in the drawing (S).
- The heading prints the two image angles in the reverse order; the larger one belongs to the
  shorter focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
