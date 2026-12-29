# Mirror telephoto lens, 100 mm, f/1.2

- lens: US4547045A/example-3
- source: US4547045A
- example: Example 3, in text.md
- type: telescope, mirrors and lenses
- elements: 6
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.584
- f_number: 1.2
- half_field_deg: 5.2
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast telephoto lens with two mirrors. The light goes through the front lens to the main
mirror, which is the silvered back of a lens, then to a small mirror behind the front lens, and from
there through a hole in the main mirror and a few small lenses to the image. A lens that is passed
twice or three times has a row for each pass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.2 degrees.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 340.832 | 7.5 | 1.5168 / 64.2 |  |
| 2 | sphere | -389.864 | 35 | air |  |
| 3 | sphere | -120.613 | 8 | 1.5168 / 64.2 |  |
| 4 | sphere | -215.796 | -8 | mirror | back of the main mirror lens, mirror |
| 5 | sphere | -120.613 | -38 | air |  |
| 6 | sphere | -375.235 | -8.5 | 1.5168 / 64.2 |  |
| 7 | sphere | -1315.789 | 8.5 | mirror | mirror at the front lens |
| 8 | sphere | -375.235 | 35 | air |  |
| 9 | sphere | 41.449 | 3 | 1.5168 / 64.2 |  |
| 10 | sphere | -120.613 | 8 | 1.5168 / 64.2 |  |
| 11 | sphere | -215.796 | 2 | 1.72825 / 28.4 |  |
| 12 | sphere | 379.795 | 6.48 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.584 | mm | 0.402 | printed | table of Example 3 in text.md |
| bf | paraxial image from the last surface of the table |  | 6.48 | mm | 0.0259 | printed | table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives a half field of 5.2 degrees for Example 1 and says that the aberrations of
  Examples 2 to 5 are about the same, so it is used here too.
- Surface 9: both patents print the radius 44.617. With it the focal length is 101.98 mm and the
  back focus 6.68 mm. With 41.449 mm both printed values follow (100.588 and 6.480 mm) and the rays
  focus as well as in the other examples, so 44.617 is a misprint. The table here has the calculated
  41.449.
- The mirrors are not named in the table. They are where the sign of the thickness turns.
- Aperture: the small mirror covers the middle of the beam. Its size is not printed.
- The patent US4456343A has the same five tables. In its Example 1 the thickness of surface 7 is
  lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
