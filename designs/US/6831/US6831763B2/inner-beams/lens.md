# Laser scanning lens with free-form faces for slanted beams, inner beams

- lens: US6831763B2/inner-beams
- source: US6831763B2
- example: Embodiment, inner beams, in text.md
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
way of the inner beams, 1.9 degrees across the scan line.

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
| 4 | XY polynomial | -427.7 | 5 | 1.48617 |  |
| 5 | sphere | -695.75 | 79.73 | air |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| term | surface 2 | surface 4 |
|---|---|---|
| K | 0 | 0 |
| x^1 y^0 | 0.1479 | 0.2186 |
| x^0 y^1 | -1.746E-05 |  |
| x^2 y^0 | 0.003473 | 0.017 |
| x^1 y^1 | 7.933E-06 |  |
| x^0 y^2 | 6.272E-05 | 2.328E-05 |
| x^3 y^0 | -1.826E-04 | -1.165E-05 |
| x^2 y^1 | 2.538E-06 |  |
| x^1 y^2 | 3.962E-06 | -1.402E-06 |
| x^0 y^3 | 2.389E-07 |  |
| x^4 y^0 | 1.742E-06 | -2.524E-06 |
| x^3 y^1 | -9.568E-07 |  |
| x^2 y^2 | 2.25E-06 | -2.448E-07 |
| x^1 y^3 | -1.412E-07 |  |
| x^0 y^4 | 1.5E-07 | 8.031E-08 |
| x^4 y^1 | 1.507E-07 |  |
| x^3 y^2 | -6.337E-08 | -1.582E-08 |
| x^2 y^3 | 6.067E-08 |  |
| x^1 y^4 | 1.284E-09 | -3.367E-10 |
| x^0 y^5 | -1.056E-10 |  |
| x^4 y^2 | -1.2E-08 | -6.608E-10 |
| x^3 y^3 | -7.722E-09 |  |
| x^2 y^4 | -1.003E-09 | 1.38E-11 |
| x^0 y^6 | 1.689E-11 | -1.236E-12 |
| x^4 y^3 | -2.315E-10 |  |
| x^3 y^4 | 1.183E-10 | -2.906E-13 |
| x^2 y^5 | -1.371E-13 |  |
| x^1 y^6 | 1.065E-12 | 1.535E-14 |
| x^4 y^4 | -6.332E-12 | -3.328E-14 |
| x^3 y^5 | 6.609E-13 |  |
| x^2 y^6 | -6.839E-13 | -1.227E-15 |
| x^0 y^8 | 6.111E-15 | -1.653E-17 |
| x^4 y^5 | -1.646E-13 |  |
| x^3 y^6 | 1.172E-13 | 2.266E-16 |
| x^4 y^6 | 2.287E-15 | -2.524E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 15.5 | 0 | 0 | 0 | 0 | decenter first |
| 6 | -0.65 | 0 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| h | height y of the light point on the drum | field 28.12 deg along the scan line, 1.9 deg across | 108 | mm | 2 | printed | half of the effective scan width of 216 mm, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the face of the turning mirror (polygon), at the printed distance in front of the
  first lens. The light goes straight on here, without the fold, and the scan angle is the field
  angle.
- The half field is along the scan line. All beams come in at 1.9 degrees across it, towards
  positive x.
- Check with a ray trace that includes all terms, for scan angles up to 28.1 degrees to both sides:
  along the scan line the focus is 0.6 to 2.1 mm behind the drum, across it 1.4 to 4.9 mm behind the
  drum. The beam lands 106.6 mm from the middle at the end of the line, and the line is straight
  within 0.02 mm.
- The mirrors behind the front lens are left out.
- The term x⁴ y⁶ of surface 4 is printed -2.5240E-14. It is taken as -2.524E-18: the lens for the
  outer beams has -2.507E-18, and with the printed number the light is not sharp at the ends of the
  line.
- The patent gives a focal length of 220 mm for the whole system; near the axis the lens has 218.6
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
