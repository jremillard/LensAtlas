# Wide-field mirror telescope with three lenses in front, F/0.695, table 1

- lens: US5796515A/table-1
- source: US5796515A
- example: Table 1, in text.md
- type: telescope, mirrors and lenses
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 0.695
- half_field_deg: 15.5
- wavelength_um: 0.588
- reading: AI

## Description

A fast system with one spherical mirror, in the manner of a Schmidt telescope, by Nikon. Three
lenses of crown glass SK4 in front correct the mirror. A curved picture lies between the lenses and
the mirror. This is the older system that the patent compares with. The table is scaled to a focal
length of 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.5 degrees.
- Image: surface 9, sphere with the radius -130.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 144.31 | 27.481 | 1.61272/58.63 |  |
| 2 | sphere | 352.245 | 36.653 | air |  |
| 3 | sphere | 315.592 | 9.161 | 1.61272/58.63 |  |
| 4 | sphere | 81.726 | 72.345 | air |  |
| 5 | sphere | infinity | 72.345 | air |  |
| 6 | sphere | -78.115 | 26.392 | 1.61272/58.63 |  |
| 7 | sphere | -91.436 | 141.74 | air |  |
| 8 | sphere | -252.818 | -150.536 | mirror |  |
| 9 | sphere | -130 |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Image: at the edge of the field, 15.5 degrees, the rays in the plane of the drawing are sharpest 4.1 mm
  from the plane through the middle of the image. The printed sphere with the radius -130 is 3.0 mm from it
  there; a radius of about -95 would fit these rays. The printed radius is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
