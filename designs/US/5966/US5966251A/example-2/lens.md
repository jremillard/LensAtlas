# Camera lens, 4 elements, 7 mm, f/2.85

- lens: US5966251A/example-2
- source: US5966251A
- example: Table 2, Example 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 2.85
- half_field_deg: 18.3
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 4 elements with
spherical surfaces only. The focal length is 7 mm at f/2.85, with a half field of 18.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.3 | air | stop |
| 2 | 4.003 | 2.7 | 1.83962 / 42.7 | element 1 |
| 3 | -4.836 | 0.1 | air |  |
| 4 | -3.775 | 0.6 | 1.76858 / 29.8 | element 2 |
| 5 | 3.338 | 0.2 | air |  |
| 6 | 13.383 | 2.4 | 1.83962 / 42.7 | element 3 |
| 7 | -4.276 | 0.2 | air |  |
| 8 | -3.201 | 0.6 | 1.51978 / 51.9 | element 4 |
| 9 | -7.23 | 0.1 | air |  |
| 10 | infinity | 1 | 1.51825 / 63.8 | plane plate |
| 11 | infinity | 1.830372 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.06 | printed | Table 2, Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a focal length of 7.0; the table gives 6.945. The other examples give 6.96 to
  7.02. The printed ratios R5/f and R7/f (0.48 and 0.61) follow.
- Bf is printed as 2.67.
- The table was read by an AI from the text of the patent and traced before it was taken.
