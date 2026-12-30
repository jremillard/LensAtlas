# Wide-field mirror telescope with three lenses in front, F/1.44, table 7

- lens: US5796515A/table-7
- source: US5796515A
- example: Table 7, in text.md
- type: telescope, mirrors and lenses
- elements: 5
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 1.44
- half_field_deg: 1.0
- wavelength_um: 3.0
- reading: AI

## Description

A fast system with one spherical mirror, in the manner of a Schmidt telescope, by Nikon. Three
lenses of zinc sulfide in front correct the mirror. A small lens in front of the image makes the
picture flat. The image lies between the lenses and the mirror. The table is scaled to a focal
length of 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 3 micrometers, the standard wavelength of the patent.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.0 degrees.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 387.253 | 3.33 | 2.25772 |  |
| 2 | sphere | infinity | 0.083 | air |  |
| 3 | sphere | 149.124 | 3.33 | 2.25772 |  |
| 4 | sphere | 118.513 | 6.576 | air |  |
| 5 | sphere | infinity | 6.576 | air |  |
| 6 | sphere | -112.2 | 3.33 | 2.25772 |  |
| 7 | sphere | -131.481 | 166.06 | air |  |
| 8 | sphere | -202.338 | -99.313 | mirror |  |
| 9 | sphere | 127.233 | -0.832 | 2.25772 |  |
| 10 | sphere | 68.927 | -3.318 | air |  |
| 11 | sphere | infinity |  |  | image |

The number in the material column is the index at 3 micrometers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
