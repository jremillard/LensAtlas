# Camera lens, 9 elements, 1 mm, f/2.1

- lens: US3958864A/example-13
- source: US3958864A
- example: Example 13 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 37.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2.1,
with a half field of 37.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.043298 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.26535 | 0.05552 | 1.61765 / 55.15 | element 1 |
| 2 | 0.76789 | 0.379649 | air |  |
| 3 | -2.33423 | 0.408954 | 1.66446 / 35.84 | element 2 |
| 4 | -1.59449 | 0.011632 | air |  |
| 5 | 0.86457 | 0.07434 | 1.744 / 44.77 | element 3 |
| 6 | 0.64179 | 0.310552 | air |  |
| 7 | 1.06323 | 0.312497 | 1.744 / 44.77 | element 4 |
| 8 | -0.69612 | 0.178818 | 1.6393 / 45.18 | element 5 |
| 9 | 2.6979 | 0.170137 | air |  |
| 10 | 6.25996 | 0.150346 | 1.72 / 50.42 | element 6 |
| 11 | -1.33957 | 0.086596 | air |  |
| 12 | -0.84073 | 0.193366 | 1.80518 / 25.43 | element 7 |
| 13 | 1.86314 | 0.073888 | air |  |
| 14 | -4.21844 | 0.107048 | 1.713 / 53.85 | element 8 |
| 15 | -1.01593 | 0.00184 | air |  |
| 16 | 44.35558 | 0.128783 | 1.78831 / 47.37 | element 9 |
| 17 | -1.30095 | 1.2709 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 13 in text.md |
| bf | paraxial focus from the last surface |  | 1.2709 | mm | 0.006 | printed | Example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius R4b' (surface 9) is printed as +1.00083. With it the focal length would be 1.455. 2.6979 is
  calculated from the printed focal length; the image distance is then also the printed one, and the
  light on the axis comes together as well as in example 12.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
