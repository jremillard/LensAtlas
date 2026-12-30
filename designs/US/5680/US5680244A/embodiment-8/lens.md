# Laser scanning lens, 2 elements, 300 mm line

- lens: US5680244A/embodiment-8
- source: US5680244A
- example: Eighth embodiment, table 8
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 23
- wavelength_um: 0.78
- reading: AI

## Description

A scanning lens for a laser printer, by Minolta. The beam already runs together when it meets the
mirror, so the lens has almost no power of its own or even a negative one, and the printer can be
shorter. The lens keeps the line sharp and the spot moving at even speed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -65.288 from surface 1.
- Stop: 34.712 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.836 | 8 | 1.51118 | element 1 |
| 2 | -94.813 | 20.544 | air |  |
| 3 | -164.251 | 18 | 1.78571 | element 2 |
| 4 | -63.535 | 318.728 | air | asphere |

Materials are given by their refractive index.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 4 | -0.00651 | 1.375E-04 | -4.202E-08 | -3.028E-12 | -4.092E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -170 | mm | 0.68 | printed | table 8 |
| bf | distance from the last surface to the image |  | 318.728 | mm | 0.8 | printed | table 8 |
| h | height of the chief ray on the drum | mirror 34.712 mm in front of surface 1, beam at 23 deg | 150.00217 | mm | 0.90001302 | printed | table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light that falls on the mirror is not parallel: it would come together 100 mm behind the
  mirror. So the object distance is -65.288 mm, on the image side of surface 1.
- Table 8 prints A6 of surface 4 as 3.028E-12. The sign must be negative: then the focus stays
  within 0.1 mm of the drum over the whole scan and the height follows the angle to 0.01 %; as
  printed the focus runs away by 17 mm at the edge.
- Check over the scan up to 23 degrees: along the scan line the focus stays within 0.1 mm of the
  drum. The height at 23 degrees is 150.00 mm; the patent gives 150.002.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
