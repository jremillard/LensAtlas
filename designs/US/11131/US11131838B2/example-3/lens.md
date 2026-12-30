# Solid lens with a mirror, 27.0 mm, example 3

- lens: US11131838B2/example-3
- source: US11131838B2
- example: Table 5 in text.md
- type: camera lens with mirror
- elements: 3
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.0
- f_number: 2.0
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: AI

## Description

Lens and mirror in one block of three glass elements, with a separate mirror, for a camera or a
projector with a wide field. By Canon Kabushiki Kaisha, from the patent "Optical system, and imaging
apparatus and projecting apparatus having the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44 degrees.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 25.3992 | 13.973 | 1.64769 / 33.8 | element 1 |
| 2 | sphere | 11.731 | 9.537 | 1.49782 / 67 | element 2 |
| 3 | sphere | -52.0012 | 17.96 | 1.55332 / 71.7 | element 3, cemented, stop |
| 4 | sphere | -59.4388 | 1 | air |  |
| 5 | even asphere | -76.3425 | -1 | mirror | mirror |
| 6 | sphere | -59.4388 | -17.96 | 1.55332 / 71.7 | element 3 again |
| 7 | sphere | 81.0118 | -1 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.691289 | 3.97193E-06 | 5.70221E-09 | -1.05669E-11 | 3.94547E-14 | -4.00744E-17 | 0 | 0 |
| 5 | -0.949416 | -3.27734E-07 | -8.65184E-10 | -8.49632E-13 | 5.73724E-15 | -1.36542E-17 | 3.27131E-20 | -3.69174E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (size, without its sign) | rays near the axis | 27 | mm | 0.06 | printed | Table 5 in text.md |
| image | distance of the image from the last surface | object at infinity | -1 | mm | 0.02 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens faces share nearly one center of curvature (monocentric lens with a mirror).
- Fields: 22.5 degrees to both sides across, and 14 to 44 degrees on one side of the axis upwards.
  The other side is free for the picture.
- The light goes back through the block after the mirror and leaves it beside the entrance; the
  picture lies on one side of the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
