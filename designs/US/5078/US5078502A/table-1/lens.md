# Five mirror relay that turns the picture, magnification 1

- lens: US5078502A/table-1
- source: US5078502A
- example: Table 1, in text.md
- type: afocal telescope
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: AI

## Description

Passes a parallel beam on through five reflections and forms an image of the entrance pupil at the
exit pupil. It turns the picture when it is rotated, for sensors on a gimbal. Two of the three
mirror surfaces are used twice. By Hughes Aircraft.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 0.325.
- Half field: 10 degrees.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 4 | air | entrance pupil |
| 2 | even asphere | -4.947 | -1.649 | mirror | primary |
| 3 | even asphere | -3.229 | 1.686 | mirror | secondary |
| 4 | even asphere | -4.11 | -1.686 | mirror | tertiary |
| 5 | even asphere | -3.229 | 1.649 | mirror | quaternary, same mirror as surface 3 |
| 6 | even asphere | -4.947 | -4 | mirror | quintary, same mirror as surface 2 |
| 7 | sphere | infinity | 0 | air | exit pupil |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.80176 | -1.5768E-05 | 2.0463E-06 | -5.6036E-07 | 1.8536E-08 |
| 3 | -4.4126 | -2.5718E-03 | -1.057E-03 | 1.9151E-04 | -3.9328E-05 |
| 4 | -0.68536 | -3.2719E-04 | 8.0543E-04 | -1.1491E-03 | 2.4936E-04 |
| 5 | -4.4126 | -2.5718E-03 | -1.057E-03 | 1.9151E-04 | -3.9328E-05 |
| 6 | -0.80176 | -1.5768E-05 | 2.0463E-06 | -5.6036E-07 | 1.8536E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_ratio | width of the leaving beam divided by that of the entering beam |  | -1 |  | 0.004 | printed | text (unity magnification) |
| pupil_height | height at which the middle ray of the pupil meets surface 7 | ray parallel to the axis at height 2.40 | -2.4 | mm | 0.01 | printed | footnote of the table, see the notes |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names no unit of length. It is called mm here.
- The pupils do not lie on the axis of the mirrors. The middle of the entrance pupil is at y =
  +2.40, that of the exit pupil at y = -2.40. The table prints -12.40 for the exit pupil. All five
  fields from -10 to +10 degrees meet surface 7 between -2.38 and -2.42, so -2.40 is meant.
- Surface 6 is the same mirror as surface 2, and surface 5 the same as surface 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
