# Laser scanning lens with slanted beams, two elements, half field 45.1 degrees

- lens: US12801062B2/table-3-2
- source: US12801062B2
- example: First embodiment, second light path, Tables 1, 2 and 3-2 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid or cylinder, even asphere, tilted and decentered, sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 234.22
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
| 1 | toroid | y: -71.1, x: 20 | 8.2 | 1.528 |  |
| 2 | toroid | y: -43.8, x: 55.26 | 87.8 | air |  |
| 3 | coordinate break |  | 0 |  | shift of the second lens |
| 4 | toroid | y: -4000, x: 37.43 | 4.3 | 1.528 |  |
| 5 | toroid | y: 380, x: -250 | 0 | air |  |
| 6 | coordinate break |  | 106.7 |  | back |
| 7 | sphere | infinity |  |  | drum |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.9464 | -9.147E-07 | 6.784E-09 | -5.767E-12 | 1.638E-15 |
| 2 | -0.9321 | -1.355E-06 | 1.719E-09 | 8.761E-13 | -1.069E-15 |
| 5 | -74.12 | -1.332E-07 | 7.206E-12 | -3.07E-16 | 6.089E-21 |

Change of the radius across the scan line:

| surface | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 6.894E-06 | 0 | 8.425E-08 | 0 | -2.679E-10 | 0 | 3.436E-13 | 0 | -1.539E-16 |
| 4 | 0 | -3.482E-07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 9.41E-09 | 1.446E-06 | -1.616E-09 | -2.793E-10 | 4.721E-13 | 4.455E-14 | -5.354E-17 | -3.936E-18 | 2.027E-21 | 1.363E-22 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 7.23 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -7.23 | 0 | 0 | 0 | 0 | decenter first |

| term | surface 2 | surface 4 | surface 5 |
|---|---|---|---|
| x^1 y^0 | 0.07661 | 0.1211 | -0.05801 |
| x^1 y^1 | 0 | 2.129E-04 | 2.002E-04 |
| x^1 y^2 | -3.906E-05 | 1.111E-05 | 2.292E-05 |
| x^1 y^3 | 0 | -1.419E-07 | -1.288E-07 |
| x^1 y^4 | 0 | -5.557E-10 | -2.627E-09 |
| x^1 y^5 | 0 | 2.589E-11 | 2.174E-11 |
| x^1 y^6 | 0 | -2.459E-13 | 2.067E-13 |
| x^1 y^7 | 0 | -2.15E-15 | -1.675E-15 |
| x^1 y^8 | 0 | 1.182E-17 | -3.209E-17 |
| x^1 y^9 | 0 | 6.13E-20 | 4.199E-20 |
| x^1 y^10 | 0 | 9.717E-23 | 1.487E-21 |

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
- The slant of 2.7 degrees and the shift of the second lens (7.23 mm, from the printed coordinates
  of its vertex, unfolded at the first mirror) are in the patent. x of this file is minus z of the
  patent, because the light runs towards minus X there; the trace gives a straight and sharp line
  only so.
- A mirror folds the light between the two lenses. It is left out here and the path is unfolded, so
  the signs of the radii and of all terms of the second lens are turned against the patent table. As
  printed they would not give an image.
- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The mirror turns about a point beside its face, so the place where the light meets it moves by a
  few tenths of a millimeter during the scan. The numbers of the next note take this into account,
  with the printed place of the axis and the printed size of the polygon.
- Check over the scan of -45.09 to 45.09 degrees with a ray trace that includes all terms, for a
  beam that is aimed at a point 2190 mm behind the mirror along the scan line and has its line focus
  at the mirror: along the scan line the focus is 1.4 to 2.4 mm behind the drum, across it 0.6 to
  1.4 mm behind the drum. The beam lands 162.94 and 162.86 mm from the middle at the two ends of the
  line.
- Across the line the drum is the image of the mirror face with a magnification of 1.40 in the
  middle.
- The light meets the mirror slanted by 2.7 degrees across the scan line and leaves it with the same
  slant, towards positive x: at the field angle a its direction is (tan 2.7°, sin a, cos a). The
  light points form a line 4.25 to 4.32 mm beside the axis; this small bend shows that the tilting
  terms are right.
- The table was read by an AI from the text of the patent and traced before it was taken.
