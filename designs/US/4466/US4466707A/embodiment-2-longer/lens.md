# Camera lens with exchangeable component, 8 elements, 58.8 mm, f/3.5

- lens: US4466707A/embodiment-2-longer
- source: US4466707A
- example: Second Embodiment in text.md
- type: camera lens with exchangeable component
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 58.8
- f_number: 3.5
- half_field_deg: 20.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with exchangeable component by Canon Kabushiki Kaisha from the patent "Variable
magnification lens system". It has 8 elements with spherical surfaces only. The focal length is 58.8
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
| 1 | 31.844 | 1.3 | 1.7552 / 27.5 | element 1 |
| 2 | 17.028 | 3.23 | 1.65844 / 50.9 | element 2 |
| 3 | 32.014 | 0.15 | air |  |
| 4 | 16.047 | 3.56 | 1.6968 / 55.5 | element 3 |
| 5 | 47.164 | 12.85 | air |  |
| 6 | -17.428 | 0.8 | 1.6968 / 55.5 | element 4 |
| 7 | 16.116 | 2 | 1.54869 / 45.6 | element 5 |
| 8 | 169.741 | 1.5 | air |  |
| 9 | 45.368 | 1.3 | 1.5927 / 35.3 | element 6 |
| 10 | 17.917 | 4.59 | 1.7725 / 49.6 | element 7 |
| 11 | -32.833 | 5.49 | air |  |
| 12 | -11.1997 | 1.7 | 1.51742 / 52.3 | element 8 |
| 13 | -17.186 | 20.00357 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.8 | mm | 0.35 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length changes by putting in another negative component and moving the front component.
  This file is the longer setting, with component 2-2; the other setting is in embodiment-2-shorter.
  The image stays at the same distance from the last lens.
- The text gives the diaphragm only in the drawing (S).
- The heading prints the two image angles in the reverse order; the larger one belongs to the
  shorter focal length.
- The heading gives 58.8 as the longer focal length. The table gives 58.50, the value of the other
  embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
