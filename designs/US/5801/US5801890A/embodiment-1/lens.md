# Camera lens, 2 elements, 6.25 mm, f/2.8

- lens: US5801890A/embodiment-1
- source: US5801890A
- example: Table 1 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.25
- f_number: 2.8
- half_field_deg: 28.5
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Taking lens system". It has 2
elements with spherical surfaces only. The focal length is 6.25 mm at f/2.8, with a half field of
28.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 3. No expected value depends on it. The text assumes it
  in the middle of the second lens.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.017 | 1.2 | 1.77621 / 49.6 | element 1 |
| 2 | -3.676 | 0.1 | air |  |
| 3 | 12.235 | 3 | 1.83962 / 43 | element 2 |
| 4 | -10.12 | 2.3 | air |  |
| 5 | infinity | 4.3 | 1.51824 / 64 |  |
| 6 | infinity | 1.524729 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.25 | mm | 0.045 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The third thickness is printed as "0.3". It is read as 3.0: with it the printed back focal length
  of 6.66 mm follows (2.3 of air, the filter counted as 4.3 / 1.51824, and the rest).
- The focal length calculated from the table is 6.288 mm, the printed one 6.25 mm.
- The patent gives the indices for the e line.
- The table was read by an AI from the text of the patent and traced before it was taken.
