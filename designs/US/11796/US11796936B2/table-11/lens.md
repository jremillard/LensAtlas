# Laser scanning lens, one element, half field 51 degrees

- lens: US11796936B2/table-11
- source: US11796936B2
- example: Third embodiment, Tables 9, 10 and 11 in text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid or cylinder, even asphere, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 120.67
- half_field_deg: 50.9932
- wavelength_um: 0.78
- reading: AI

## Description

A one-element scanning lens for a compact laser printer, by Canon, from the patent US11796936B2. Its
two faces are not symmetric along the line. The patent is about thin-film coatings on the polygon
mirror; the three embodiments differ in the angle at which the beam meets the mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it. y is positive on the side of the light source.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve across the line, z = c x²
  / (1 + sqrt(1 - c² x²)) with c = 1/Rs(y), is added parallel to the axis.
- Refractive index is at 780 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The curvature across the scan line changes along it: 1/Rs(y) = 1/Rs + D1 y + D2 y² + D3 y³ + ...
  (D1 is called E1 in the patent, and so on). The radius cell has Rs, the value on the axis.

## System

- Object at infinity.
- Stop: 13.8 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 50.9932 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 99.804, x: -25.651 | 6 | 1.535 |  |
| 2 | toroid | y: -178.52, x: -6.9175 | 105.2 | air |  |
| 3 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -13.857 | 3.7017E-05 | -2.3668E-05 | 1.7452E-08 | 4.5046E-08 | -2.8171E-12 | -4.6012E-11 | -1.0489E-14 | 1.6493E-14 |
| 2 | 35.248 | 2.2717E-05 | -1.0971E-05 | 1.7891E-08 | 1.9021E-10 | 5.9792E-11 | 1.9231E-11 | -2.1503E-14 | -1.9718E-14 |

Change of the radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0013954 | -5.5879E-06 | 8.0622E-07 | 1.5036E-07 | 2.3162E-09 | -3.4561E-10 | -2.7439E-12 | 2.6094E-13 | 4.9306E-15 | -4.0201E-16 |
| 2 | -9.9062E-04 | 1.5936E-04 | 2.4836E-07 | -6.1519E-07 | -1.095E-09 | 1.2218E-09 | 3.8412E-12 | -1.1163E-12 | -4.8575E-17 | -2.5912E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 50.9932 deg | 107 | mm | 0.93 | printed | text.md, Table 9 (width of the scanned surface) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The beam comes from a lens (surfaces 4 and 5 of the patent table) that is not part of this file.
  From its printed radii and its phase function the beam aims at a point 914 mm behind the mirror
  along the line, and it has its line focus 0.95 mm in front of the mirror. With these two values
  the light is sharp close to the drum over the whole line.
- The patent prints a law for the place on the line in place of a focal length: y = (K/a) tan(a t),
  with K = 109.843 mm.
- The text says that the curve across the line lies in a plane that contains the normal of the
  surface. The trace gives an even focus over the line only if that curve is added parallel to the
  axis; so it is given here.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -50.993 to 50.993 degrees with a ray trace that includes all terms, for a
  beam that is aimed at a point 914 mm behind the mirror along the scan line and has its line focus
  at the mirror (0.95 mm in front of it): along the scan line the focus is 1.2 to 1.6 mm in front of
  the drum, across it 12.3 to 14.9 mm in front of the drum. The beam lands 106.23 and 106.93 mm from
  the middle at the two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 4.59 in the
  middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
