# Camera lens with exchangeable component, 9 elements, 41 mm, f/3.5

- lens: US4466707A/embodiment-1-shorter
- source: US4466707A
- example: First Embodiment in text.md
- type: camera lens with exchangeable component
- elements: 9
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
magnification lens system". It has 9 elements with spherical surfaces only. The focal length is 41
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
| 1 | 30.446 | 1.3 | 1.80518 / 25.4 | element 1 |
| 2 | 19.238 | 2.97 | 1.60311 / 60.7 | element 2 |
| 3 | 33.002 | 0.15 | air |  |
| 4 | 15.577 | 3.85 | 1.6968 / 55.5 | element 3 |
| 5 | 41.822 | 4.14 | air |  |
| 6 | -27.059 | 2 | 1.7725 / 49.6 | element 4 |
| 7 | -15.347 | 0.8 | 1.5231 / 50.8 | element 5 |
| 8 | 21.502 | 1 | air |  |
| 9 | 38.382 | 1.3 | 1.5927 / 35.3 | element 6 |
| 10 | 15.718 | 3.29 | 1.7725 / 49.6 | element 7 |
| 11 | -51.995 | 6.25 | air |  |
| 12 | -9.8177 | 1.7 | 1.59551 / 39.2 | element 8 |
| 13 | -13.56 | 0.15 | air |  |
| 14 | 178.137 | 3 | 1.6968 / 55.5 | element 9 |
| 15 | -289.663 | 18.66076 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41 | mm | 0.164 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length changes by putting in another negative component and moving the front component.
  This file is the shorter setting, with component 2-1; the other setting is in embodiment-1-longer.
  The image stays at the same distance from the last lens.
- The text gives the diaphragm only in the drawing (S).
- The length from the first surface to the image divided by the focal length is printed as 1.23; the
  table gives 1.233.
- The table was read by an AI from the text of the patent and traced before it was taken.
