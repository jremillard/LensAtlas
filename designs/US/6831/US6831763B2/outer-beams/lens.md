# Laser scanning lens with free-form faces for slanted beams, outer beams

- lens: US6831763B2/outer-beams
- source: US6831763B2
- example: Embodiment, outer beams, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, tilted and decentered
- materials: refractive index
- configurations: 1
- object: infinity
- half_field_deg: 28.1
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a color laser printer, by Pentax. Four beams for four drums meet one polygon at
a slant and pass through one common front lens; each drum has its own rear lens. The faces are
polynomials in x and y and keep the scan line straight although the beams are slanted. This is the
way of the outer beams, 5.2 degrees across the scan line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y runs along the scan line, x across it.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius and r² = x² + y².
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- Refractive index is at 780 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: 62.61 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 for drawings.
- Half field: 28.1 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -185.41 | 10 | 1.48617 |  |
| 2 | XY polynomial | -67 | 132.47 | air |  |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | -400.9 | 8 | 1.48617 |  |
| 5 | sphere | -695.72 | 79.73 | air |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| term | surface 2 | surface 4 |
|---|---|---|
| K | 0 | 0 |
| x^1 y^0 | 0.4031 | 0.4237 |
| x^0 y^1 | -1.569E-04 |  |
| x^2 y^0 | 1.657E-04 | 0.01451 |
| x^1 y^1 | -7.755E-05 |  |
| x^0 y^2 | 4.105E-04 | 1.541E-04 |
| x^3 y^0 | 4.429E-06 | 7.927E-06 |
| x^2 y^1 | 3.505E-05 |  |
| x^1 y^2 | 5.045E-07 | -1.95E-07 |
| x^0 y^3 | 3.165E-06 |  |
| x^4 y^0 | -2.008E-07 | -2.344E-06 |
| x^3 y^1 | -3.966E-06 |  |
| x^2 y^2 | 4.054E-06 | -2.092E-07 |
| x^1 y^3 | -1.284E-06 |  |
| x^0 y^4 | 1.629E-07 | 7.053E-08 |
| x^4 y^1 | 1.377E-07 |  |
| x^3 y^2 | -1.246E-08 | -1.328E-08 |
| x^2 y^3 | 1.701E-07 |  |
| x^1 y^4 | 1.655E-08 | -8.329E-10 |
| x^0 y^5 | -1.482E-10 |  |
| x^4 y^2 | -1.121E-08 | -6.564E-10 |
| x^3 y^3 | -6.023E-09 |  |
| x^2 y^4 | -2.201E-09 | 3.809E-11 |
| x^0 y^6 | 1.771E-11 | -6.217E-13 |
| x^4 y^3 | -1.366E-10 |  |
| x^3 y^4 | 1.118E-10 | 1.669E-13 |
| x^2 y^5 | -1.214E-12 |  |
| x^1 y^6 | 5.248E-12 | 3.06E-14 |
| x^4 y^4 | -6.409E-12 | -3.29E-14 |
| x^3 y^5 | 1.461E-12 |  |
| x^2 y^6 | -1.412E-12 | -3.07E-15 |
| x^0 y^8 | 7.825E-15 | -3.454E-17 |
| x^4 y^5 | -1.549E-13 |  |
| x^3 y^6 | 9.399E-14 | 2.494E-16 |
| x^4 y^6 | 1.889E-15 | -2.507E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 42 | 0 | 0 | 0 | 0 | decenter first |
| 6 | 3.62 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 28.12 deg along the scan line, 5.2 deg across | 108 | mm | 2 | printed | half of the effective scan width of 216 mm, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The half field is along the scan line. All beams come in at 5.2 degrees across it, towards
  positive x.
- Check with a ray trace that includes all terms, for scan angles up to 28.1 degrees to both sides:
  along the scan line the focus is 0.5 mm in front of the drum to 1.0 mm behind it, across it 0.6 to
  1.7 mm behind the drum. The beam lands 107.8 mm from the middle at the end of the line, and the
  line is straight within 0.06 mm.
- The mirrors behind the front lens are left out.
- The patent gives a focal length of 220 mm for the whole system; near the axis the lens has 219.9
  mm.
- The term y⁸ of surface 4 is printed 3.4540E-17. It is taken as -3.454E-17, with the sign of the
  lens for the inner beams: when this term is left free, the best line comes with -3.50E-17. The end
  of the line then lies at 107.8 mm (220 mm times the angle gives 107.9; 107.1 with the printed
  sign), and the focus along the line, up to 4.7 mm in front of the drum at the ends with the
  printed sign, comes to within 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
