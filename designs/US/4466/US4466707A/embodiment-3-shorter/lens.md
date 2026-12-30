# Camera lens with exchangeable component, 7 elements, 41 mm, f/3.5

- lens: US4466707A/embodiment-3-shorter
- source: US4466707A
- example: Third Embodiment in text.md
- type: camera lens with exchangeable component
- elements: 7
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
magnification lens system". It has 7 elements with spherical surfaces only. The focal length is 41
mm at f/3.5, with a half field of 27.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.985 | 1.3 | 1.7552 / 27.5 | element 1 |
| 2 | 11.422 | 5.14 | 1.6968 / 55.5 | element 2 |
| 3 | 47.278 | 3.86 | air |  |
| 4 | -25.038 | 2 | 1.7725 / 49.6 | element 3 |
| 5 | -14.204 | 0.8 | 1.53172 / 48.9 | element 4 |
| 6 | 23.346 | 1.5 | air |  |
| 7 | 41.641 | 1.3 | 1.5927 / 35.3 | element 5 |
| 8 | 22.44 | 3.88 | 1.7725 / 49.6 | element 6 |
| 9 | -34.586 | 4.28 | air |  |
| 10 | -11.246 | 1.7 | 1.51742 / 52.3 | element 7 |
| 11 | -15.42 | 22.3107 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41 | mm | 0.164 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length changes by putting in another negative component and moving the front component.
  This file is the shorter setting, with component 2-1; the other setting is in embodiment-3-longer.
  The image stays at the same distance from the last lens.
- The text gives the diaphragm only in the drawing (S).
- The heading prints the two image angles in the reverse order; the larger one belongs to the
  shorter focal length.
- The length from the first surface to the image divided by the focal length is printed as 1.17; the
  table gives 1.172.
- The table was read by an AI from the text of the patent and traced before it was taken.
