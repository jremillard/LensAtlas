# f-theta scanning lens for red and infrared lasers, three lenses

- lens: US5694251A/table-2
- source: US5694251A
- example: Table 2, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- half_field_deg: 31.25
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
- Half field: 31.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1039 | air | deflecting mirror |
| 2 | -1.19973 | 0.02474 | 1.80518 / 25.5 |  |
| 3 | 7.58872 | 0.05332 | air |  |
| 4 | 2.00978 | 0.09895 | 1.72342 / 38.0 |  |
| 5 | -0.17584 | 0.02474 | 1.80518 / 25.5 |  |
| 6 | -0.46377 | 1.0838 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.016 | printed | text: scaled to a focal length of 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are in units of the focal length, written here as mm. The printed focal length is 1 at
  the middle wavelength of 750 nm. At the d line the table gives 1.0140.
- The lens is made for lasers of 680, 750 and 810 nm. The indices and Abbe numbers are those of the
  d line.
- The patent prints a field curvature of 0.014 and an f-theta error of 2.39 %, without saying how
  they are measured. A ray trace over the half field gives focus shifts of the same size, so the
  table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
