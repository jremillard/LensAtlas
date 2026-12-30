# Laser scanning lens with slanted beams, two elements, half field 45.1 degrees

- lens: US12801062B2/table-6-2
- source: US12801062B2
- example: Second embodiment, second light path, Tables 4, 5 and 6-2 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, tilted and decentered, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 235.62
- half_field_deg: 45.09
- wavelength_um: 0.79
- reading: AI

## Description

An f-theta lens for a color laser printer, by Canon, from the patent US12801062B2. Two beams,
slanted up and down by 2.7 degrees, share the first lens, whose last face has an upper and a lower
part; each beam then has its own second lens. This is the lower beam, which is folded by a mirror
before its second lens.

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
| 1 | toroid | y: -70.66, x: 20 | 8.2 | 1.528 |  |
| 2 | toroid | y: -43.69, x: 34.51 | 87.8 | air |  |
| 3 | coordinate break |  | 0 |  | shift of the second lens |
| 4 | toroid | y: -4000, x: 43.88 | 4.3 | 1.528 |  |
| 5 | toroid | y: 376.8, x: -107.4 | 0 | air |  |
| 6 | coordinate break |  | 106.7 |  | back |
| 7 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.84 | -8.279E-07 | 6.693E-09 | -5.668E-12 | 1.627E-15 |
| 2 | -0.959 | -1.31E-06 | 1.629E-09 | 9.682E-13 | -1.037E-15 |
| 5 | -75.88 | -1.316E-07 | 6.963E-12 | -2.883E-16 | 5.597E-21 |

Change of the radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 |
|---|---|---|---|---|---|
| 2 | 6.426E-07 | 1.145E-07 | -3.029E-10 | 3.69E-13 | -1.754E-16 |
| 4 | -8.351E-07 | 0 | 0 | 0 | 0 |
| 5 | 1.142E-06 | -3.24E-10 | 4.668E-14 | -3.817E-18 | 1.197E-22 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 7.23 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -7.23 | 0 | 0 | 0 | 0 | decenter first |

| term | surface 2 | surface 4 | surface 5 |
|---|---|---|---|
| x^1 y^0 | 0.064 | 0.1199 | -0.05958 |
| x^1 y^1 | 0 | 3.345E-04 | 3.21E-04 |
| x^1 y^2 | -5.394E-05 | 1.051E-05 | 2.282E-05 |
| x^1 y^3 | 0 | -1.483E-07 | -1.373E-07 |
| x^1 y^4 | 0 | -5.34E-10 | -2.784E-09 |
| x^1 y^5 | 0 | 2.399E-11 | 2.153E-11 |
| x^1 y^6 | 0 | -2.767E-13 | 1.997E-13 |
| x^1 y^7 | 0 | -1.964E-15 | -1.737E-15 |
| x^1 y^8 | 0 | 9.096E-18 | -3.364E-17 |
| x^1 y^9 | 0 | 6.123E-20 | 5.247E-20 |
| x^1 y^10 | 0 | 1.768E-22 | 1.366E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 45.09 deg | 163 | mm | 0.65 | printed | text.md, Table 4 (half of the scanning width) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The beam comes from a lens (surfaces 3 and 4 of the patent table) that is not part of this file.
  From its printed radii and its phase function the beam aims at a point about 2190 mm behind the
  mirror along the line, and it has its line focus close to the mirror. With this the light is sharp
  on the drum over the whole line.
- The slant of 2.7 degrees and the shift of the second lens (7.23 mm, from the printed coordinates
  of its vertex, unfolded at the first mirror) are in the patent. x of this file is minus z of the
  patent, because the light runs towards minus X there; the trace gives a straight and sharp line
  only so.
- A mirror folds the light between the two lenses. It is left out here and the path is unfolded, so
  the signs of the radii and of all terms of the second lens are turned against the patent table. As
  printed they would not give an image.
- Some rows of the table have lost an empty cell; their values belong to the last column, as the
  other embodiments show.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -45.09 to 45.09 degrees with a ray trace that includes all terms, for a
  beam that is aimed at a point 2190 mm behind the mirror along the scan line and has its line focus
  at the mirror: along the scan line the focus is 0.7 to 2.0 mm behind the drum, across it 0.8 mm in
  front of the drum to 1.7 mm behind it. The beam lands 162.93 and 162.86 mm from the middle at the
  two ends of the line.
- Across the line the drum is the image of the mirror face with a magnification of 1.17 in the
  middle.
- The light meets the mirror slanted by 2.7 degrees across the scan line and leaves it with the same
  slant, towards positive x: at the field angle a its direction is (tan 2.7°, sin a, cos a). The
  light points form a line 4.27 to 4.33 mm beside the axis; this small bend shows that the tilting
  terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
