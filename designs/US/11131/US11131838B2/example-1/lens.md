# Solid lens with a mirror, 8.1 mm, example 1

- lens: US11131838B2/example-1
- source: US11131838B2
- example: Table 1 in text.md
- type: camera lens with mirror
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.1
- f_number: 2.0
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

Lens and mirror in one block of two glass elements, for a camera or a projector with a wide field.
By Canon Kabushiki Kaisha, from the patent "Optical system, and imaging apparatus and projecting
apparatus having the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 10 | 10 | 1.51608 / 64.1 | element 1 |
| 2 | sphere | infinity | 5.405 | 1.51608 / 64.1 | element 2, cemented, stop |
| 3 | sphere | -20 | -5.67 | mirror | mirror on the back of element 2 |
| 4 | sphere | infinity | -0.1 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (size, without its sign) | rays near the axis | 8.1 | mm | 0.06 | printed | Table 1 in text.md |
| image | distance of the image from the last surface | object at infinity | -0.1 | mm | 0.02 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens faces share nearly one center of curvature (monocentric lens with a mirror).
- Fields: 15 degrees to both sides across, and 15 to 35 degrees on one side of the axis upwards. The
  other side is free for the picture.
- The light goes back through the block after the mirror and leaves it beside the entrance; the
  picture lies on one side of the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
