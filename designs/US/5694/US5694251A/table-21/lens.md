# f-theta scanning lens for lasers of red, green and blue light, three lenses, one aspheric surface

- lens: US5694251A/table-21
- source: US5694251A
- example: Table 21, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 27.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.19093 | air | deflecting mirror |
| 2 | 0.60502 | 0.09489 | 1.62280 / 56.9 | asphere |
| 3 | -0.15804 | 0.01898 | 1.54041 / 51.0 |  |
| 4 | -1.0449 | 0.09063 | air |  |
| 5 | -0.24204 | 0.02372 | 1.57845 / 41.7 |  |
| 6 | -0.5534 | 0.73573 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -1.9206 | -3.3812E+00 | 1.6691E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | text: scaled to a focal length of 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text leaves the indices of glass 1.54041 (Abbe number 51.0) and 1.57845 (Abbe number 41.7)
  blank. The index was calculated from the focal length of 1 and the printed image distance, and the
  glass with this Abbe number was taken. Both then agree with the table.
- All lengths are in units of the focal length, written here as mm. The printed focal length is 1 at
  the middle wavelength of 532 nm. It is nearly the same at the d line.
- The lens is made for lasers of 473, 532 and 680 nm. The indices and Abbe numbers are those of the
  d line.
- The patent prints a field curvature of 0.011 and an f-theta error of 1.01 %, without saying how
  they are measured. A ray trace over the half field gives focus shifts of the same size, so the
  table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
