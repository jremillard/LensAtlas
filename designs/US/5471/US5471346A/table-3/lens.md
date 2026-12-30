# US5471346A: telescope that makes a parallel beam 2.62 times narrower

- lens: US5471346A/table-3
- source: US5471346A
- example: Table III, in text.md
- type: afocal telescope
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 0.688
- wavelength_um: 0.5876
- reading: AI

## Description

A Cassegrain telescope with two spherical mirrors. A corrector of two lenses stands in front; the
small mirror is a silvered spot on the back of the last lens. This one has no picture plane: a
parallel beam goes in and a parallel beam 2.62 times narrower comes out.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 25.
- Half field: 0.688 degrees.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 18.685 | air | entrance pupil, stop |
| 2 | sphere | -36.281 | 5.359 | 1.62004 / 36.37 |  |
| 3 | sphere | -48.542 | 1.071 | air |  |
| 4 | sphere | -87.8614 | 5.359 | 1.51680 / 63.14 |  |
| 5 | sphere | -50 | 42.681 | air |  |
| 6 | sphere | -150 | -42.681 | mirror | primary mirror |
| 7 | sphere | -50 | 100 | mirror | secondary mirror, on the back of the last lens |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h_mirror1 | height of the edge ray at the primary mirror | parallel light, height 12.5 mm | 12.8955 | mm | 0.01 | printed | Table IV |
| h_mirror2 | height of the edge ray at the secondary mirror | parallel light, height 12.5 mm | 4.7633 | mm | 0.01 | printed | Table IV |
| beam_ratio | width of the beam in front of the telescope divided by the width behind it |  | 2.62 |  | 0.01 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the index of the second lens is printed as 1.51009. With it the light behind the
  telescope is not parallel. With 1.51680, the index of the common glass BK7 with nearly the same
  Abbe number, it is parallel, and the ray heights and slopes printed in Table IV follow.
- There is no image. The last thickness, 100 mm, only gives the drawing an end.
- Field: Table IV prints the slope of the chief ray in the entrance pupil, 0.0120. This is an angle
  of 0.688 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
