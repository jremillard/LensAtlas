# f-theta scanning lens for red and infrared lasers, three lenses, one aspheric surface

- lens: US5694251A/table-11
- source: US5694251A
- example: Table 11, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 31.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0795 | air | deflecting mirror |
| 2 | -0.7177 | 0.02484 | 1.51680 / 64.2 |  |
| 3 | -6.02623 | 0.08604 | air | asphere |
| 4 | 5.67504 | 0.09937 | 1.65844 / 50.9 |  |
| 5 | -0.17857 | 0.02484 | 1.72825 / 28.3 |  |
| 6 | -0.4185 | 1.10872 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 4383.87 | 8.706E-01 | -1.0612E+02 | 3.5625E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.016 | printed | text: scaled to a focal length of 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are in units of the focal length, written here as mm. The printed focal length is 1 at
  the middle wavelength of 810 nm. At the d line the table gives 1.0063.
- The lens is made for lasers of 750, 810 and 870 nm. The indices and Abbe numbers are those of the
  d line.
- The patent prints a field curvature of 0.002 and an f-theta error of 0.82 %, without saying how
  they are measured. A ray trace over the half field gives focus shifts of the same size, so the
  table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
