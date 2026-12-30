# Single-element laser scanning lens with an anamorphic face, f 142 mm

- lens: US5710654A/example-2
- source: US5710654A
- example: Example 2, table 2
- type: laser scanning lens
- elements: 1
- surfaces: sphere, even asphere, anamorphic asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 42
- wavelength_um: 0.785
- reading: AI

## Description

A single plastic lens for a laser printer, by Fuji Xerox. The first face is an asphere with
different curves along and across the scan line, the second a toric face. One lens keeps the line
flat and the spot moving at even speed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 785 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR ((1-DP)
  x² + (1+DP) y²)⁵.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve along the scan line is
  turned about an axis parallel to the scan line.

## System

- Object at infinity.
- Stop: 31.7728 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | anamorphic asphere | y: 105, x: -1635.03 | 10 | 1.519139 | element 1, asphere |
| 2 | toroid | y: -239.872, x: -15.5992 | 138.52 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 14.304 | -1.653E-06 | 3.321373E-10 | -2.400104E-13 | -7.39597E-17 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -48180.1 | -35.6949 | -1.07262E-05 | -4.071718E-11 | -2.001258E-10 | -1.775172E-17 | -0.757251 | 0.902483 | -1.04029 | -0.977536 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 142.086 | mm | 0.05 | printed | table 2 |
| h | height of the chief ray along the scan line | mirror 31.7728 mm in front of surface 1, beam at 42 deg | 104.2 | mm | 1.5 | printed | focal length times angle |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check over the scan up to 42 degrees: along the scan line the focus lies between -1.1 and +1.2 mm
  from the drum, across it between -16.7 and +4.5 mm if the line focus stands exactly on the mirror.
  The spot is at 104.85 mm at the end.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
