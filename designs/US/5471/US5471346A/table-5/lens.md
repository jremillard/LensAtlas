# US5471346A: telescope with a flat picture, focal length 158 mm

- lens: US5471346A/table-5
- source: US5471346A
- example: Table V, in text.md
- type: mirror telescope
- elements: 4
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 158.089
- f_number: 6.324
- wavelength_um: 0.5876
- reading: AI

## Description

A Cassegrain telescope with two spherical mirrors. A corrector of three lenses stands in front; the
small mirror is a silvered spot on the back of the last lens. Both mirrors have the same radius,
which makes the picture flat.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 51.898 | air | entrance pupil, stop |
| 2 | sphere | -72.9714 | 2 | 1.43700 / 90.70 |  |
| 3 | sphere | -90.5128 | 1 | air |  |
| 4 | sphere | 1262.1112 | 2 | 1.56732 / 42.84 |  |
| 5 | sphere | 89.9431 | 1 | air |  |
| 6 | sphere | 90.2546 | 8 | 1.62014 / 63.49 |  |
| 7 | sphere | -250 | 50 | air |  |
| 8 | sphere | -250 | -50 | mirror | primary mirror |
| 9 | sphere | -250 | 65.217 | mirror | secondary mirror, on the back of the last lens |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 158.089 | mm | 0.632 | printed | table |
| bf | distance from the secondary mirror to the image |  | 65.217 | mm | 0.05 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the distance from the last lens to the primary mirror is printed as 1.000 mm. The
  secondary mirror is on the back of that lens, 50.000 mm from the primary mirror, so it must be
  50.000. With it the focal length is 158.089 mm and the image lies at 65.217 mm, both as printed.
- F-number: focal length divided by the printed width of the beam, 25 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
