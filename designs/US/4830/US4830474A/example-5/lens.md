# Camera lens, 7 elements, 36.26 mm, f/2.8

- lens: US4830474A/example-5
- source: US4830474A
- example: Example 5 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.26
- f_number: 2.8
- half_field_deg: 30.82
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system". It
has 7 elements with spherical surfaces only. The focal length is 36.26 mm at f/2.8, with a half
field of 30.82 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.82 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.38 | 3.57 | 1.7725 / 49.6 | element 1 |
| 2 | -190.39 | 1.56 | air |  |
| 3 | -31.41 | 1.38 | 1.62588 / 35.7 | element 2 |
| 4 | 28.56 | 1.57 | air |  |
| 5 | -31.46 | 3.28 | 1.7725 / 49.6 | element 3 |
| 6 | -19.66 | 1.77 | air |  |
| 7 | infinity | 2.48 | air | stop |
| 8 | 32.99 | 2.48 | 1.834 / 37.2 | element 4 |
| 9 | -22.97 | 1.57 | 1.59551 / 39.2 | element 5 |
| 10 | -74.32 | 1 | air |  |
| 11 | -17.24 | 1.46 | 1.72825 / 28.5 | element 6 |
| 12 | 44.46 | 1.47 | air |  |
| 13 | -30.64 | 3.86 | 1.7725 / 49.6 | element 7 |
| 14 | -14.44 | 26.50442 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.26 | mm | 0.145 | printed | Example 5 in text.md |
| f_front | focal length of surfaces 1 to 6, the lens without its auxiliary lens |  | 82.4 | mm | 0.4 | printed | Example 5 in text.md, f_1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Space 7 is printed as 1.48. With 2.48 the printed focal length and the printed ratio f1/F = 2.271
  follow; the two other printed ratios, which do not depend on this space, agree as printed.
- Surfaces 1 to 6 are the master lens, which also works alone (longer focal length, f/5.6). The
  other surfaces are the auxiliary lens behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
