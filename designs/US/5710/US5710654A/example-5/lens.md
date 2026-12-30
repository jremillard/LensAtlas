# Single-element laser scanning lens with an anamorphic face, f 142 mm

- lens: US5710654A/example-5
- source: US5710654A
- example: Example 5, table 5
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
- Stop: 37.9511 in front of surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/50 for drawings.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | anamorphic asphere | y: 210, x: -1557.28 | 10 | 1.519139 | element 1, asphere |
| 2 | toroid | y: -112.255, x: -17.4844 | 139.949 | air | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.246558 | -5.1203E-07 | 3.15534E-11 | -8.710767E-14 | 7.447563E-18 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -52336.4 | -70.9272 | -1.62639E-05 | -1.880175E-11 | 1.471565E-11 | -1.775172E-17 | -0.872811 | 0.440916 | -1.16363 | -0.977536 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 142.42 | mm | 0.05 | printed | table 5 |
| h | height of the chief ray along the scan line | mirror 37.9511 mm in front of surface 1, beam at 42 deg | 104.4 | mm | 1.5 | printed | focal length times angle |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check over the scan up to 42 degrees: along the scan line the focus lies between +0.1 and +0.8 mm
  from the drum, across it between -14.7 and +3.0 mm if the line focus stands exactly on the mirror.
  The spot is at 105.15 mm at the end.
- The stop is the turning mirror. The light goes straight on here, and the scan angle is the field
  angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
