# Camera lens, 2 elements

- lens: US9395516B2/table-1
- source: US9395516B2
- example: Table 1, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging device". It has 2 elements with
spherical surfaces only. The patent prints no focal length; the table gives 49.92 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.5168 / 63.9 |  |
| 2 | infinity | 14 | air |  |
| 3 | infinity | 1 | 1.5168 / 63.9 |  |
| 4 | infinity | 0.01 | 1.6 | adhesive |
| 5 | infinity | 1.3 | 1.5168 / 63.9 | element 1 |
| 6 | -11.013 | 0.01 | 1.6 | adhesive |
| 7 | -11.013 | 1 | 1.834 / 37.2 | element 2 |
| 8 | -17.3464 | 49.61 | air |  |
| 9 | infinity | 0.7 | 1.5168 / 63.9 |  |
| 10 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.7 | mm | 1 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 49.92 mm follows from the table.
- Surfaces 4 and 6 are layers of adhesive with an index of 1.6. The patent prints no Abbe number for
  them.
