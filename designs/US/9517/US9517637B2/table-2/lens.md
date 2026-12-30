# Laser scanning lens with slanted beams, two elements, half field 33.7 degrees

- lens: US9517637B2/table-2
- source: US9517637B2
- example: Second embodiment, Table 2 in text.md
- type: laser scanning lens
- elements: 3
- surfaces: toroid or cylinder, even asphere, tilted and decentered, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 186.7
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
| 2 | -3.18148E-04 | -2.09291E-06 | 9.88514E-09 | -1.79866E-11 | 4.94033E-14 | -2.31615E-16 | 6.36284E-19 | -6.60858E-04 | -7.65312E-07 | -8.73464E-11 | 3.86522E-11 | -5.02473E-14 | -8.42653E-16 | 2.81742E-18 |
| 5 | 1.6855E-04 | -9.96398E-09 | -3.28608E-11 | 2.17776E-14 | -4.55015E-18 | 0 | 0 | 2.31614E-04 | -7.12543E-08 | 5.67682E-11 | -2.69336E-14 | 5.08418E-18 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 4 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -4 | 0 | 0 | 0 | 0 | decenter first |

| term | surface 4 | surface 5 |
|---|---|---|
| x^1 y^0 | -0.00374303 | -0.082 |
| x^1 y^1 | -3.70279E-04 | -3.617E-04 |
| x^1 y^2 | 4.0863E-06 | 1.43906E-05 |
| x^1 y^3 | 2.41952E-07 | 2.49572E-07 |
| x^1 y^4 | -9.64388E-10 | -6.58172E-09 |
| x^1 y^5 | -1.07296E-09 | -9.3545E-10 |
| x^1 y^6 | 6.96837E-12 | 8.43076E-12 |
| x^1 y^7 | 1.17625E-12 | 9.38275E-13 |
| x^1 y^8 | -8.00827E-15 | -6.915E-15 |
| x^1 y^9 | -6.34532E-16 | -4.67583E-16 |
| x^1 y^10 | 3.03992E-18 | 2.32157E-18 |
| x^1 y^11 | 1.50062E-19 | 1.01048E-19 |
| x^1 y^12 | -5.01662E-22 | -3.6537E-22 |
| x^1 y^13 | -1.18408E-23 | -7.24272E-24 |
| x^3 y^0 | 0 | 0 |
| x^3 y^1 | 0 | 6.09598E-06 |
| x^3 y^2 | 0 | 5.2276E-08 |
| x^3 y^3 | 0 | -1.35705E-09 |
| x^3 y^4 | 0 | -2.24533E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the drum, taken as the image of a parallel beam along the scan line | field 0 deg | 83.2892 | mm | 0.61 | printed | text.md, table |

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
  line the focus is 0.0 to 0.8 mm in front of the drum, across it 0.3 to 0.7 mm behind the drum. The
  beam lands 109.95 and 110.02 mm from the middle at the two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 1.76 in the
  middle.
- The light meets the mirror slanted by 3 degrees across the scan line and leaves it with the same
  slant, towards positive x: at the field angle a its direction is (tan 3°, sin a, cos a). The light
  points form a line 5.72 to 5.78 mm beside the axis; this small bend shows that the tilting terms
  are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
