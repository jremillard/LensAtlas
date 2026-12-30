# Laser scanning lens with slanted beams, two elements, half field 45.1 degrees

- lens: US12801062B2/table-3-1
- source: US12801062B2
- example: First embodiment, first light path, Tables 1, 2 and 3-1 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, tilted and decentered, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 232.66
- half_field_deg: 45.09
- wavelength_um: 0.79
- reading: AI

## Description

An f-theta lens for a color laser printer, by Canon, from the patent US12801062B2. Two beams,
slanted up and down by 2.7 degrees, share the first lens, whose last face has an upper and a lower
part; each beam then has its own second lens. This is the upper beam, which goes straight to its
second lens.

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
- The curvature across the scan line changes along it: 1/Rs(y) = 1/Rs + D1 y + D2 y² + D3 y³ + ...
  (D1 is called E1 in the patent, and so on). The radius cell has Rs, the value on the axis.
- The XY terms are added to the toroid: the sum of the coefficients times x^m y^n.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: 26 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 45.09 degrees.
- Wavelengths: 0.79 um. The main one is 0.79 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -71.1, x: 20 | 8.2 | 1.528 |  |
| 2 | toroid | y: -42.95, x: 25 | 69.3 | air |  |
| 3 | coordinate break |  | 0 |  | shift of the second lens |
| 4 | toroid | y: -4000, x: 37.08 | 4.3 | 1.528 | printed +4000 |
| 5 | toroid | y: 350.1, x: -154 | 0 | air |  |
| 6 | coordinate break |  | 125.2 |  | back |
| 7 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.9464 | -9.147E-07 | 6.784E-09 | -5.767E-12 | 1.638E-15 |
| 2 | -0.5155 | -3.477E-07 | 1.69E-09 | 1.11E-12 | -1.224E-15 |
| 5 | -87.53 | -2.02E-07 | 1.609E-11 | -9.313E-16 | 2.524E-20 |

Change of the radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.522E-05 | 0 | 8.486E-10 | 0 | -2.508E-11 | 0 | 7.607E-15 | 0 | 1.61E-17 |
| 4 | 0 | -7.458E-07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | -1.278E-07 | 1.813E-06 | -3.24E-09 | -3.041E-10 | 1.339E-12 | 3.082E-14 | -2.009E-16 | -1.954E-18 | 9.859E-21 | 5.812E-23 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | -5.03 | 0 | 0 | 0 | 0 | decenter first |
| 6 | 5.03 | 0 | 0 | 0 | 0 | decenter first |

| term | surface 2 | surface 4 | surface 5 |
|---|---|---|---|
| x^1 y^0 | -0.02124 | -0.1007 | 0.02315 |
| x^1 y^1 | 0 | -2.129E-04 | -2.002E-04 |
| x^1 y^2 | 3.321E-05 | -1.314E-05 | -2.37E-05 |
| x^1 y^3 | 0 | 1.161E-07 | 1.056E-07 |
| x^1 y^4 | 0 | 1.765E-09 | 3.675E-09 |
| x^1 y^5 | 0 | -1.616E-11 | -1.409E-11 |
| x^1 y^6 | 0 | 3.014E-13 | -3.052E-13 |
| x^1 y^7 | 0 | 1.061E-15 | 9.733E-16 |
| x^1 y^8 | 0 | -1.306E-17 | 6.574E-17 |
| x^1 y^9 | 0 | -1.657E-20 | -1.728E-20 |
| x^1 y^10 | 0 | -8.536E-22 | -3.96E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 45.09 deg | 163 | mm | 0.65 | printed | text.md, Table 1 (half of the scanning width) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The beam comes from a lens (surfaces 3 and 4 of the patent table) that is not part of this file.
  From its printed radii and its phase function the beam aims at a point about 2190 mm behind the
  mirror along the line, and it has its line focus close to the mirror. With this the light is sharp
  on the drum over the whole line.
- The slant of 2.7 degrees and the shift of the second lens (5.03 mm, from the printed coordinates
  of its vertex) are in the patent. x of this file is minus z of the patent, because the light runs
  towards minus X there; the trace gives a straight and sharp line only so.
- Surface 4 (first face of the second lens): the radius along the line is printed as +4000. It is
  taken as -4000, like in the second and third embodiment. The end of the line then lies 162.9 mm
  from the middle, as the scanning width of 326 mm asks; as printed it is 158 mm.
- The row B4 of the table has lost one empty cell. The values are put to surfaces 1, 2 and 5: only
  so does all light pass the lens.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -45.09 to 45.09 degrees with a ray trace that includes all terms, for a
  beam that is aimed at a point 2190 mm behind the mirror along the scan line and has its line focus
  at the mirror: along the scan line the focus is 1.4 to 2.4 mm behind the drum, across it 0.4 to
  1.1 mm behind the drum. The beam lands 162.96 and 162.89 mm from the middle at the two ends of the
  line.
- Across the line the drum is the image of the mirror face with a magnification of 1.42 in the
  middle.
- The light meets the mirror slanted by 2.7 degrees across the scan line and leaves it with the same
  slant, towards negative x: at the field angle a its direction is (tan -2.7°, sin a, cos a). The
  light points form a line 3.48 to 3.55 mm beside the axis; this small bend shows that the tilting
  terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
