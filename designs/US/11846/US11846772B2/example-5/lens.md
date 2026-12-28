# Three-mirror freeform telescope objective, 600 mm, f/3, 4 deg field

- lens: US11846772B2/example-5
- source: US11846772B2
- example: example 5, tables 7 to 9 of the text
- type: telescope, mirrors
- elements: 3
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: infinity
- focal_length_mm: 600
- f_number: 3
- half_field_deg: 2
- wavelength_um: 0.5876
- reading: AI

## Description

An objective of three tilted mirrors without anything in the way of the light, by Vrije Universiteit
Brussel, from the patent "Optical design methods for imaging systems and optical systems designed
therewith". The mirrors are XY polynomials up to order 6. The patent finds the coefficients by
solving equations that make chosen image faults zero, not by trial. The mirror plane of the whole
objective is x-z.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 200.
- Fields, field angle in deg as (x, y): (0, 0), (2, 0), (-2, 0), (0, 2).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 400 | air | plane in front of the mirrors |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -2524.67 | 0 | mirror | mirror 1, stop |
| 4 | coordinate break |  | -332.34 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | -1064.35 | 0 | mirror | mirror 2 |
| 7 | coordinate break |  | 429.63 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -825.57 | 0 | mirror | mirror 3 |
| 10 | coordinate break |  | -519.54 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity |  |  | image |

| term | surface 3 | surface 6 | surface 9 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 1.565E-006 | -1.263E-006 | 6.467E-007 |
| x^0 y^2 | -1.565E-006 | 1.263E-006 | -6.467E-007 |
| x^3 y^0 | -5.067E-008 |  | -2.692E-008 |
| x^1 y^2 | -6.916E-008 | -8.131E-008 | -4.199E-008 |
| x^4 y^0 | 7.808E-011 | -8.383E-013 | -3.138E-011 |
| x^2 y^2 | 1.647E-010 | 3.918E-011 | -7.090E-011 |
| x^0 y^4 | 7.746E-011 | 8.338E-013 | -4.355E-011 |
| x^5 y^0 | -4.931E-014 |  | -5.776E-014 |
| x^3 y^2 | 1.237E-013 | 2.598E-012 | 1.830E-013 |
| x^1 y^4 | -1.821E-013 | -1.524E-012 | -2.703E-013 |
| x^6 y^0 | 9.282E-017 | -6.183E-019 | -7.897E-017 |
| x^4 y^2 | 5.162E-015 | 8.280E-014 | 7.971E-015 |
| x^2 y^4 | -7.195E-015 | -1.233E-013 | -1.217E-014 |
| x^0 y^6 | 4.474E-017 | 6.117E-019 | -5.593E-017 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | -16.665 | 0 | decenter first |
| 4 | 0 | 0 | 0 | 16.665 | 0 | tilts first |
| 5 | 218.55 | 0 | 0 | -11.237 | 0 | decenter first |
| 7 | 0 | 0 | 0 | 11.237 | 0 | tilts first |
| 8 | 82.382 | 0 | 0 | -1.2052 | 0 | decenter first |
| 10 | 0 | 0 | 0 | 1.2052 | 0 | tilts first |
| 11 | 122.48 | 0 | 0 | 0.012043 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length, from the chief ray in the image | fields (0, 0) and (0, 0.1) | 600 | mm | 1 | printed | system parameters |
| f2 | focal length, from the chief ray in the image | fields (0, 0) and (0.1, 0) | 600 | mm | 1 | printed | system parameters |

## Printed but not compared

- Spot diagram in FIG. 22. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer.
- The patent gives a shift in x and a turn about y for each mirror, with "same angle back after
  surface". So the turns are undone after each surface, but the shifts stay and add up. Read this
  way the light goes through the middle of every surface, and the focal length is 600 mm in both
  directions.
- The size of the pupil is 600 / 3 = 200 mm.
- The tables have a radius plus terms X2Y0 and X0Y2, which make the curvatures in x and y different.
- One coefficient of mirror 1 is printed as "7.746-011" and is read as 7.746E-011.
- Examples 1 to 4 of the patent are ordinary lenses with rotation symmetry. They are not in the
  LensAtlas yet.
