# Light, compact lens for a digital camera, 35.0 mm

- lens: US7075736B1/table-3
- source: US7075736B1
- example: Table 3, FIG. 5, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.02
- wavelength_um: 0.5876
- reading: AI

## Description

A short, light and very fast camera lens by Boeing for small aircraft and spacecraft. It needs only
four elements and leaves 10 mm in front of the chip.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.32647 | 7 | 1.55232/63.46 | PSK3, asphere |
| 2 | -391.7632 | 3 | air |  |
| 3 | -28.98024 | 2 | 1.71736/29.51 | SF1 |
| 4 | 18.26125 | 0.9112846 | air |  |
| 5 | infinity | 2.775979 | air | stop |
| 6 | 40.1985 | 4 | 1.744/44.72 | LAF2, asphere |
| 7 | -19.54904 | 11.64467 | air |  |
| 8 | 16.2611 | 2 | 1.744/44.72 | LAF2 |
| 9 | 10.76643 | 10 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -0.2071472 |
| 6 | -20.90341 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image behind the last surface |  | 10 | mm | 0.12 | printed | Table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length was calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
