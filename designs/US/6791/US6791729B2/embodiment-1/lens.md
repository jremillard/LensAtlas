# Laser scanning lens, 2 elements, half field 40.6 degrees

- lens: US6791729B2/embodiment-1
- source: US6791729B2
- example: The scanning lens of the first embodiment, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 227.91
- half_field_deg: 40.6
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer or copier for A3 paper that writes with several beams at once,
by Ricoh. Two plastic lenses with different curvatures in both directions; the curvature across the
scan line changes along the line, so that the light spot and the distance of the lines stay the
same. Across the scan line it images the mirror face onto the drum, so that a tilted face does no
harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: Cs(Y) = 1/Rs0 + D1 Y + D2 Y² + … + D12 Y¹²
  (B1 to B12 in the patent), with Y along the scan line. The radius cell has Rs0, the value on the
  axis. The radius is measured in the plane parallel to the axis.
- Surface 4 across the scan line: z = Cs x² / (1 + sqrt(1 - (1+C0) Cs² x²)) + sum of the terms x^m
  y^n.

## System

- Object at infinity.
- Stop: 71.6 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 40.6 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -1030.233346, x: -89.518927 | 30 | 1.523978 |  |
| 2 | toroid | y: -109.082474, x: -110.881332 | 66.3 | air |  |
| 3 | toroid | y: 1493.654587, x: -70.072432 | 8.5 | 1.523978 |  |
| 4 | toroid | y: 1748.5839, x: -28.034612 | 159.3 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -404.1619 | 6.005017E-08 | -7.538155E-13 | -4.036824E-16 | 4.592164E-20 | -2.396524E-24 | 0 |
| 2 | -0.5427642 | 9.539024E-08 | 4.882194E-13 | -1.198993E-16 | 5.029989E-20 | -5.654269E-24 | 0 |
| 3 | 54.79389 | -7.606757E-09 | -6.311203E-13 | 6.133813E-17 | -1.482144E-21 | 2.429275E-26 | -1.688771E-30 |
| 4 | -548.874 | -4.978348E-08 | 2.325104E-12 | -7.619465E-17 | 3.32273E-21 | -3.571328E-26 | -2.198782E-30 |

Change of the curvature across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -9.317851E-06 | 3.269905E-06 | 4.132497E-09 | -4.207716E-10 | -1.170114E-12 | 4.37064E-14 | 2.347965E-16 | -6.212795E-18 | -3.967994E-20 | -3.873869E-21 | 3.816823E-24 | 4.535843E-25 |
| 2 | 0 | -3.652575E-07 | 0 | 2.336762E-11 | 0 | 8.426224E-14 | 0 | -1.026127E-17 | 0 | -2.202344E-21 | 0 | 1.224555E-26 |
| 3 | 0 | -8.701573E-08 | 0 | 2.829315E-11 | 0 | -1.93008E-15 | 0 | 2.766862E-20 | 0 | 2.176995E-24 | 0 | -6.107799E-29 |
| 4 | -1.440188E-06 | 4.696142E-07 | 1.853999E-11 | -4.153092E-11 | -8.494278E-16 | 2.193172E-15 | 9.003631E-19 | -9.271637E-21 | -1.328111E-22 | -1.409647E-24 | 5.520183E-27 | 4.513104E-30 |

Conic constant of surface 4 across the scan line:

| surface | C0 |
|---|---|
| 4 | -0.9999999 |

Higher terms of surface 4 across the scan line:

| term | surface 4 |
|---|---|
| x^4 y^0 | -1.320849E-07 |
| x^4 y^2 | -1.087674E-11 |
| x^4 y^4 | -9.022577E-16 |
| x^4 y^6 | -7.344134E-20 |
| x^6 y^0 | 9.396622E-09 |
| x^6 y^2 | 1.14884E-12 |
| x^6 y^4 | 8.063518E-17 |
| x^6 y^6 | -1.473844E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 40.6 deg | 161.5 | mm | 2 | printed | effective scanning width ±161.5 mm, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- Check over the scan of -40.6 to 40.6 degrees with a ray trace that includes all terms: along the
  scan line the focus is 0.6 to 0.7 mm in front of the drum, across it 0.3 to 3.1 mm in front of the
  drum. The beam lands 161.72 mm from the middle at the end of the line.
- The same scanning lens is in US6781729B2, US6788444B2, US6867890B2 and US6833940B2 with small
  differences: US6788444B2 prints 66.622, 8.5 and 161.216 mm for the last three spaces and the index
  1.527238. These texts also name two glass plates of 1.9 mm for the housing and against sound,
  which this table leaves out.
- The lens in front of the mirror, which makes the line on the mirror face, is not in this table.
- The text shifts both lenses by 0.2 mm along the scan line (d12 and d13). Here they are centered.
- The table was read by an AI from the text of the patent and traced before it was taken.
