# f-theta scanning lens for lasers of red, green and blue light, three lenses

- lens: US5694251A/table-8
- source: US5694251A
- example: Table 8, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- half_field_deg: 27.85
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for laser printers and film recorders that work with three colors at the same time, by Fuji
Photo Film. The three laser beams must meet at every point of the line. A single lens and a cemented
pair do it. From the patent "F.theta. lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 27.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.14278 | air | deflecting mirror |
| 2 | -1.61585 | 0.0238 | 1.60000 / 42.5 |  |
| 3 | 1.80042 | 0.04427 | air |  |
| 4 | 1.08641 | 0.09519 | 1.49700 / 81.6 |  |
| 5 | -0.18913 | 0.01904 | 1.65844 / 50.9 |  |
| 6 | -0.3289 | 1.06515 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | text: scaled to a focal length of 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of lens 3 is printed as 1.64844. With 1.65844, the glass with this Abbe number that the
  other tables use, the focal length is 1.000 and the image distance 1.065, as printed. With 1.64844
  they are 0.978 and 1.041. 1.65844 is used.
- All lengths are in units of the focal length, written here as mm. The printed focal length is 1 at
  the middle wavelength of 532 nm. It is nearly the same at the d line.
- The lens is made for lasers of 473, 532 and 680 nm. The indices and Abbe numbers are those of the
  d line.
- The patent prints a field curvature of 0.002 and an f-theta error of 1.44 %, without saying how
  they are measured. A ray trace over the half field gives focus shifts of the same size, so the
  table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
