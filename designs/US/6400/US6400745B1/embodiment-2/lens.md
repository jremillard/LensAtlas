# Laser beam shaper that makes an even square of light, with a 10 times smaller copy

- lens: US6400745B1/embodiment-2
- source: US6400745B1
- example: Tables 1, 2 and 3 (second embodiment), in text.md
- type: laser beam shaper
- elements: 8
- surfaces: sphere, toroid or cylinder, freeform XY polynomial, diffractive
- materials: refractive index
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

A laser diode shines brightest in the middle and wider in one direction than in the other. This
system by Minolta makes a small square of even light from it, for example to melt spots with a
laser. For each direction it has a cylinder lens that makes the light parallel and a plate with a
diffraction grating that spreads the light evenly and gathers it at the plane S (surface 13), as a
square of 61.5 um. Four lenses then copy the square 10 times smaller. The first embodiment ends at
the plane S.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y is the direction in which the light of the laser spreads most (first direction), x the other one
  (second direction).
- Toroid: the first radius is in the YZ plane, the second in the XZ plane.
- Biconic with XY polynomial: z = (cy y² + cx x²) / (1 + sqrt(1 - cy² y² - cx² x²)) + sum of the
  coefficients times x^m y^n, with cx and cy one over the radii. The faces with these terms are
  cylinders with an aspheric curve.
- Diffractive surface: it adds the optical path φ(x, y) = sum of the terms C x^m y^n, in mm at 780
  nm, first order. A negative term in x² or y² focuses. The table of the phase terms has the C.
- Refractive index is that of the table (Nd in the patent), used at 780 nm.

## System

- Object: 0.26 in front of surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.216.
- Field: not given. The laser is on the axis.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.25 | 1.51118 | window of the laser |
| 2 | sphere | infinity | 1.25 | air |  |
| 3 | sphere | infinity | 5 | 1.51118 | prism |
| 4 | sphere | infinity | 9.74 | air |  |
| 5 | toroid | y: -41, x: infinity | 2.5 | 1.82489 | first collimator |
| 6 | biconic with XY polynomial | y: -10.5, x: infinity | 2 | air |  |
| 7 | sphere | infinity | 1 | 1.45367 | first shaping element |
| 8 | sphere | infinity | 18.262 | air | diffractive |
| 9 | toroid | y: infinity, x: -328.927 | 3.6 | 1.82489 | second collimator |
| 10 | biconic with XY polynomial | y: infinity, x: -29.587 | 2 | air |  |
| 11 | sphere | infinity | 1 | 1.45367 | second shaping element |
| 12 | sphere | infinity | 135.138 | air | diffractive |
| 13 | sphere | infinity | 71.33 | air | even square of light |
| 14 | sphere | 12.327 | 3.1 | 1.79215 |  |
| 15 | sphere | 8.526 | 23.4 | air |  |
| 16 | sphere | 95.873 | 3.8 | 1.79215 |  |
| 17 | sphere | -33.148 | 6.2 | air |  |
| 18 | sphere | 17.045 | 3.8 | 1.79215 |  |
| 19 | sphere | 59.611 | 2 | air |  |
| 20 | sphere | 7.173 | 3.9 | 1.79215 |  |
| 21 | sphere | 7.996 | 5.64 | air |  |
| 22 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| term | surface 6 | surface 10 |
|---|---|---|
| K | 0 | 0 |
| x^4 y^0 |  | 2.4968E-06 |
| x^0 y^4 | 3.5983E-05 |  |
| x^6 y^0 |  | 2.34E-09 |
| x^0 y^6 | 2.7655E-07 |  |
| x^8 y^0 |  | 1.9149E-12 |
| x^0 y^8 | 1.8736E-09 |  |
| x^10 y^0 |  | 1.6199E-15 |
| x^0 y^10 | 2.0435E-11 |  |

Diffractive surface, terms of the optical path that it adds:

| term | surface 8 | surface 12 |
|---|---|---|
| x^0 y^2 | -0.003278 |  |
| x^0 y^4 | 1.9675E-05 |  |
| x^0 y^6 | -1.1492E-06 |  |
| x^0 y^8 | -3.6168E-08 |  |
| x^0 y^10 | 3.1172E-09 |  |
| x^2 y^0 |  | -0.0038376 |
| x^4 y^0 |  | 2.9369E-05 |
| x^6 y^0 |  | -2.2406E-06 |
| x^8 y^0 |  | -9.2102E-08 |
| x^10 y^0 |  | 1.0368E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length of surfaces 5 to 6 in the YZ plane (fL1) |  | 16.5 | mm | 0.1 | printed | text.md, paragraph 15 |
| f2 | focal length of surfaces 7 to 8 in the YZ plane, with the diffraction (fD1) |  | 153 | mm | 1 | printed | text.md, paragraph 15 |
| f3 | focal length of surfaces 9 to 10 in the XZ plane (fL2) |  | 39.2 | mm | 0.2 | printed | text.md, paragraph 15 |
| f4 | focal length of surfaces 11 to 12 in the XZ plane, with the diffraction (fD2) |  | 130 | mm | 1 | printed | text.md, paragraph 15 |
| f5 | focal length of surfaces 14 to 21 (the reduction optics) |  | 9 | mm | 0.05 | printed | text.md, paragraph 56 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths follow from the table: 16.50, 152.5, 39.20, 130.3 and 9.00 mm.
- Check with rays from the laser: behind surface 6 the light is parallel in y and behind surface 10
  in x, up to the edge of the beam. At the plane S all rays within the angles of the laser (12.5
  degrees in y, 4.5 degrees in x) land within 0.03 mm of the axis in y and 0.07 mm in x, as an even
  square of 0.06 mm asks. At the image they land within 0.007 mm.
- The numerical aperture is the sine of half the printed angle of 25 degrees in the first direction.
  In the second direction it is 0.078.
- The table was read by an AI from the text of the patent and traced before it was taken.
