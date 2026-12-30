# Camera lens with exchangeable component, 8 elements, 41 mm, f/3.5

- lens: US4466707A/embodiment-2-shorter
- source: US4466707A
- example: Second Embodiment in text.md
- type: camera lens with exchangeable component
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41
- f_number: 3.5
- half_field_deg: 27.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with exchangeable component by Canon Kabushiki Kaisha from the patent "Variable
magnification lens system". It has 8 elements with spherical surfaces only. The focal length is 41
mm at f/3.5, with a half field of 27.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.844 | 1.3 | 1.7552 / 27.5 | element 1 |
| 2 | 17.028 | 3.23 | 1.65844 / 50.9 | element 2 |
| 3 | 32.014 | 0.15 | air |  |
| 4 | 16.047 | 3.56 | 1.6968 / 55.5 | element 3 |
| 5 | 47.164 | 4.42 | air |  |
| 6 | -26.976 | 2 | 1.7725 / 49.6 | element 4 |
| 7 | -17.626 | 0.8 | 1.53172 / 48.9 | element 5 |
| 8 | 24.572 | 1.5 | air |  |
| 9 | 45.368 | 1.3 | 1.5927 / 35.3 | element 6 |
| 10 | 17.917 | 4.59 | 1.7725 / 49.6 | element 7 |
| 11 | -32.833 | 5.49 | air |  |
| 12 | -11.1997 | 1.7 | 1.51742 / 52.3 | element 8 |
| 13 | -17.186 | 20.00427 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41 | mm | 0.164 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length changes by putting in another negative component and moving the front component.
  This file is the shorter setting, with component 2-1; the other setting is in embodiment-2-longer.
  The image stays at the same distance from the last lens.
- The text gives the diaphragm only in the drawing (S).
- The heading prints the two image angles in the reverse order; the larger one belongs to the
  shorter focal length.
- The length from the first surface to the image divided by the focal length is printed as 1.22; the
  table gives 1.221.
- The table was read by an AI from the text of the patent and traced before it was taken.
