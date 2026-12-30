# Wide-field mirror telescope with three lenses in front, F/1.43, table 5

- lens: US5796515A/table-5
- source: US5796515A
- example: Table 5, in text.md
- type: telescope, mirrors and lenses
- elements: 5
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 1.43
- half_field_deg: 3.0
- wavelength_um: 0.347
- reading: AI

## Description

A fast system with one spherical mirror, in the manner of a Schmidt telescope, by Nikon. Three
lenses of quartz in front correct the mirror. A small lens in front of the image makes the picture
flat. The image lies between the lenses and the mirror. The table is scaled to a focal length of 100
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 347 nm, the standard wavelength of the patent.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.0 degrees.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 170.65 | 13.946 | 1.47748 |  |
| 2 | sphere | -5457.978 | 1.59 | air |  |
| 3 | sphere | 171.31 | 3.333 | 1.47748 |  |
| 4 | sphere | 94.496 | 60.221 | air |  |
| 5 | sphere | -132.515 | 8.619 | 1.47748 |  |
| 6 | sphere | -182.818 | 153.02 | air |  |
| 7 | sphere | -205.89 | -97.025 | mirror |  |
| 8 | sphere | -32.777 | -5.62 | 1.47748 |  |
| 9 | sphere | infinity | -2.721 | air |  |
| 10 | sphere | infinity |  |  | image |

The number in the material column is the index at 347 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
