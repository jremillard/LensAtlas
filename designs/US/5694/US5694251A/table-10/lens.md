# f-theta scanning lens for red and infrared lasers, three lenses, one aspheric surface

- lens: US5694251A/table-10
- source: US5694251A
- example: Table 10, in text.md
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
| 1 | infinity | 0.11999 | air | deflecting mirror |
| 2 | -1.65445 | 0.02475 | 1.48749 / 70.4 | asphere |
| 3 | 26.55325 | 0.07455 | air |  |
| 4 | 2.88037 | 0.09941 | 1.63930 / 45.1 |  |
| 5 | -0.2144 | 0.02485 | 1.80518 / 25.5 |  |
| 6 | -0.44731 | 1.0449 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -7.7304 | 2.513E-01 | 1.4333E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.016 | printed | text: scaled to a focal length of 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are in units of the focal length, written here as mm. The printed focal length is 1 at
  the middle wavelength of 750 nm. At the d line the table gives 1.0023.
- The lens is made for lasers of 680, 750 and 810 nm. The indices and Abbe numbers are those of the
  d line.
- The patent prints a field curvature of 0.001 and an f-theta error of 0.89 %, without saying how
  they are measured. A ray trace over the half field gives focus shifts of the same size, so the
  table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
