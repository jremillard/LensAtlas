# Laser scanning lens of two plastic elements, 228 mm, 300 mm line

- lens: US6771407B2/example-1
- source: US6771407B2
- example: Example 1, tables 1 to 4 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- half_field_deg: 37.6
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer or copier with 1200 dots per inch or more, by Ricoh. It has two
plastic lenses. The patent is about the heat of the fast turning mirror: the first lens gets warmer
than the second one on purpose, so that their changes of focus cancel. Each face has its own curve
across the scan line that changes along the line, with unequal halves on two of the faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: 1/Rs(y) = 1/Rs + B1 y + B2 y² + B3 y³ + ….
  The radius cell has Rs, the value on the axis.
- Refractive index is at 780 nm and 25 °C, the wavelength of the laser.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 2 mm
  for drawings.
- Half field: 37.6 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 71.6 | air | stop, turning mirror (polygon) |
| 2 | toroid | y: -1030.233346, x: -89.518927 | 30 | 1.523978 | asphere |
| 3 | toroid | y: -109.082474, x: -110.881332 | 66.3 | air | asphere |
| 4 | toroid | y: 1493.654587, x: -70.072432 | 8.5 | 1.523978 | asphere |
| 5 | toroid | y: 1748.5839, x: -28.034612 | 159.33 | air | asphere |
| 6 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -404.1619 | 6.005017E-08 | -7.538155E-13 | -4.036824E-16 | 4.592164E-20 | -2.396524E-24 | 0 |
| 3 | -0.5427642 | 9.539024E-08 | 4.882194E-13 | -1.198993E-16 | 5.029989E-20 | -5.654269E-24 | 0 |
| 4 | 54.79389 | -7.606757E-09 | -6.311203E-13 | 6.133813E-17 | -1.482144E-21 | 2.429275E-26 | -1.688771E-30 |
| 5 | -548.874 | -4.978348E-08 | 2.325104E-12 | -7.619465E-17 | 3.32273E-21 | -3.571328E-26 | -2.198782E-30 |

Change of the radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | D11 | D12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -9.317851E-06 | 3.269905E-06 | 4.132497E-09 | -4.207716E-10 | -1.170114E-12 | 4.37064E-14 | 2.347965E-16 | -6.212795E-18 | -3.967994E-20 | -3.873869E-21 | 3.816823E-24 | 4.535843E-25 |
| 3 | 0 | -3.652575E-07 | 0 | 2.336762E-11 | 0 | 8.426224E-14 | 0 | -1.026127E-17 | 0 | -2.202344E-21 | 0 | 1.224555E-26 |
| 4 | 0 | -8.701573E-08 | 0 | 2.829315E-11 | 0 | -1.93008E-15 | 0 | 2.766862E-20 | 0 | 2.176995E-24 | 0 | -6.107799E-29 |
| 5 | -1.440188E-06 | 4.696142E-07 | 1.853999E-11 | -4.153092E-11 | -8.494278E-16 | 2.193172E-15 | 9.003631E-19 | -9.271637E-21 | -1.328111E-22 | -1.409647E-24 | 5.520183E-27 | 4.513104E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 228.15 | mm | 1.5 | printed | magnification of 8.45 along the scan line times the focal length of 27 mm of the coupling lens, text.md |
| h | height y of the light point on the drum | beam at 37.6 deg | 150 | mm | 0.8 | printed | image height of 150 mm in Table 9 of the third example, which has the same lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror (polygon). The light goes straight on here, without the fold,
  and the scan angle is the field angle. In truth the laser comes in at 60 degrees to the axis, and
  the mirror has 5 faces with an inscribed radius of 18 mm.
- Both lenses are shifted by 0.2 mm along the scan line in the patent. They are centered here.
- Check over the scan with the turning polygon and the shift: the focus along the line lies 0.6 to
  0.7 mm in front of the drum everywhere, and across it within 1.4 mm. The height of the point is
  the focal length of 228.3 mm times the angle within 0.1 mm.
- The last face also has terms for a cross curve that is not a circle (C00 = -0.9999999, I00 to I06,
  K00 to K06 in table 4). They act only on rays far from the middle of the thin beam and are left
  out.
- Left out: a glass lens in front of the turning mirror, 3 mm thick with the index 1.51119, first
  face with the radius 23 across the scan line, second face plane, 44.8 mm in front of the mirror.
- Examples 2, 3 and 4 of the patent have the same two lenses. They differ in the small lenses in
  front of the turning mirror.
- The table was read by an AI from the text of the patent and traced before it was taken.
