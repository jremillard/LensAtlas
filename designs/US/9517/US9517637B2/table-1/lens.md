# Laser scanning lens with slanted beams, two elements, half field 33.7 degrees

- lens: US9517637B2/table-1
- source: US9517637B2
- example: First embodiment, Table 1 in text.md
- type: laser scanning lens
- elements: 3
- surfaces: toroid or cylinder, even asphere, tilted and decentered, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 186.84
- half_field_deg: 33.7034
- wavelength_um: 0.79
- reading: AI

## Description

An f-theta lens for a color laser printer, by Canon, from the patent "Imaging optical element and
optical scanning apparatus including the same". Several beams meet the polygon mirror slanted from
above and below, so that one mirror serves all colors; the second lens has a face that tilts along
the line to keep the lines straight and the spots round.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it. y is positive on the side of the light source.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve across the line, z = c x²
  / (1 + sqrt(1 - c² x²)) with c = 1/Rs(y), is added parallel to the axis.
- Refractive index is at 790 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The radius across the scan line changes along it: Rs(y) = Rs (1 + D2 y² + D4 y⁴ + D6 y⁶ + ...).
  The radius cell has Rs, the value on the axis. D2s and so on are for positive y, D2e and so on for
  negative y.
- The XY terms are added to the toroid: the sum of the coefficients times x^m y^n.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: 20 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 33.7034 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -35.2242, x: 25 | 5 | 1.52397 |  |
| 2 | toroid | y: -26.0825, x: 25 | 51.5 | air |  |
| 3 | coordinate break |  | 0 |  | shift of the second lens |
| 4 | toroid | y: -500, x: 67.2041 | 4 | 1.52397 |  |
| 5 | toroid | y: 4527.56, x: -39.3184 | 0 | air |  |
| 6 | coordinate break |  | 49.6208 |  | back |
| 7 | sphere | infinity | 1.8 | 1.51052 | dust cover glass |
| 8 | sphere | infinity | 83.2892 | air |  |
| 9 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.400206 | -7.94385E-07 | 4.77804E-08 | -1.88017E-10 | 2.1646E-13 |
| 2 | -0.498269 | -1.67241E-06 | 1.79489E-08 | -3.80662E-11 | -1.42499E-14 |
| 5 | 24.7351 | -8.18332E-07 | 2.03331E-10 | -4.63275E-14 | 5.04782E-18 |

Change of the radius across the scan line:

| surface | D2s | D4s | D6s | D8s | D10s | D12s | D14s | D2e | D4e | D6e | D8e | D10e | D12e | D14e |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.00101812 | 1.07403E-06 | 1.02216E-09 | -7.86035E-12 | 3.527E-14 | -9.81483E-17 | 4.22006E-19 | -1.34972E-04 | -2.57645E-06 | 4.67739E-09 | 2.56285E-11 | -3.13067E-14 | -7.2406E-16 | 2.4278E-18 |
| 5 | 2.19788E-04 | -5.37734E-08 | 2.41751E-11 | -6.18982E-15 | 1.47563E-19 | 0 | 0 | 1.88869E-04 | -4.24498E-08 | 1.0831E-11 | -3.15369E-15 | 6.16511E-19 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 4 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -4 | 0 | 0 | 0 | 0 | decenter first |

| term | surface 4 | surface 5 |
|---|---|---|
| x^1 y^0 | -0.00374303 | -0.082 |
| x^1 y^1 | 1.30162E-04 | 1.13879E-04 |
| x^1 y^2 | 1.18453E-05 | 2.14052E-05 |
| x^1 y^3 | 1.22595E-06 | 1.03615E-06 |
| x^1 y^4 | -5.22012E-09 | -1.03619E-08 |
| x^1 y^5 | -1.69045E-09 | -1.32291E-09 |
| x^1 y^6 | 7.38913E-12 | 9.34102E-12 |
| x^1 y^7 | 1.30376E-12 | 9.56821E-13 |
| x^1 y^8 | -7.74143E-15 | -7.29328E-15 |
| x^1 y^9 | -5.58022E-16 | -3.84053E-16 |
| x^1 y^10 | 3.26067E-18 | 2.7473E-18 |
| x^1 y^11 | 1.28442E-19 | 8.46577E-20 |
| x^1 y^12 | -6.13027E-22 | -4.84846E-22 |
| x^1 y^13 | -1.29544E-23 | -8.43748E-24 |
| x^3 y^0 | 0 | 0 |
| x^3 y^1 | 0 | -6.3195E-06 |
| x^3 y^2 | 0 | 4.7159E-08 |
| x^3 y^3 | 0 | 1.54371E-09 |
| x^3 y^4 | 0 | -1.36129E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the image of a parallel beam along the scan line | field 0 deg | 83.2892 | mm | 0.73 | printed | text.md, table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text shifts the second lens by 4.0 mm across the line, towards the beam; its direction follows
  from the trace: only so are the spots sharp and the line straight.
- The dust cover glass in front of the drum is part of the table.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -33.703 to 33.703 degrees with a ray trace that includes all terms, for a
  beam that is parallel along the scan line and has its line focus at the mirror: along the scan
  line the focus is 0.1 to 0.7 mm in front of the drum, across it 0.1 to 0.6 mm behind the drum. The
  beam lands 110.00 and 109.98 mm from the middle at the two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 1.76 in the
  middle.
- The light meets the mirror slanted by 3 degrees across the scan line and leaves it with the same
  slant, towards positive x: at the field angle a its direction is (tan 3°, sin a, cos a). The light
  points form a line 5.72 to 5.78 mm beside the axis; this small bend shows that the tilting terms
  are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
