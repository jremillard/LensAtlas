# Four-mirror freeform telescope objective, 600 mm, f/3, 6 deg field

- lens: US11846772B2/example-6
- source: US11846772B2
- example: example 6, tables 10 to 12 of the text
- type: telescope, mirrors
- elements: 4
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: infinity
- focal_length_mm: 600
- f_number: 3
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: AI

## Description

An objective of four tilted mirrors without anything in the way of the light, by Vrije Universiteit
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
- Stop: surface 6.
- Entrance pupil diameter 200.
- Fields, field angle in deg as (x, y): (0, 0), (3, 0), (-3, 0), (0, 3).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 400 | air | plane in front of the mirrors |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | 2470.91 | 0 | mirror | mirror 1 |
| 4 | coordinate break |  | -190.631 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | 1188.102 | 0 | mirror | mirror 2, stop |
| 7 | coordinate break |  | 408.854 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 1656.755 | 0 | mirror | mirror 3 |
| 10 | coordinate break |  | 188.468 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | 906.196 | 0 | mirror | mirror 4 |
| 13 | coordinate break |  | 104.814 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

| term | surface 3 | surface 6 | surface 9 | surface 12 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 8.595E-006 | 1.210E-005 | -5.739E-005 | -3.265E-005 |
| x^0 y^2 | -8.595E-006 | -1.210E-005 | 5.739E-005 | 3.265E-005 |
| x^3 y^0 | -3.042E-007 | -2.297E-007 | -3.637E-007 | -1.110E-007 |
| x^1 y^2 | 1.836E-007 | 1.048E-007 | -1.799E-007 | -3.723E-007 |
| x^4 y^0 | 4.194E-010 | 8.244E-011 | -1.289E-011 | -5.320E-010 |
| x^2 y^2 | 1.344E-010 | 8.811E-011 | 4.554E-010 | -5.895E-010 |
| x^0 y^4 | 8.537E-011 | 1.163E-011 | 1.885E-011 | 9.258E-011 |
| x^5 y^0 | -6.357E-013 | -1.624E-013 | -3.079E-018 | -4.933E-013 |
| x^3 y^2 | -7.110E-013 | -4.824E-013 | -3.271E-012 | -3.695E-012 |
| x^1 y^4 | 3.896E-013 | 1.276E-013 | -1.630E-012 | -1.309E-012 |
| x^6 y^0 | 1.209E-015 | 2.430E-016 | 1.494E-018 | 4.236E-017 |
| x^4 y^2 | 3.718E-016 | 5.138E-017 | 1.055E-015 | -8.482E-015 |
| x^2 y^4 | 2.756E-016 | 1.351E-016 | -8.218E-017 | -1.131E-014 |
| x^0 y^6 | -4.743E-017 | -2.833E-017 | 6.957E-018 | -1.299E-016 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | -30.462 | 0 | decenter first |
| 4 | 0 | 0 | 0 | 30.462 | 0 | tilts first |
| 5 | 342.83 | 0 | 0 | -39.011 | 0 | decenter first |
| 7 | 0 | 0 | 0 | 39.011 | 0 | tilts first |
| 8 | -125.76 | 0 | 0 | -68.703 | 0 | decenter first |
| 10 | 0 | 0 | 0 | 68.703 | 0 | tilts first |
| 11 | 322.41 | 0 | 0 | -95.066 | 0 | decenter first |
| 13 | 0 | 0 | 0 | 95.066 | 0 | tilts first |
| 14 | -285.23 | 0 | 0 | -75.153 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length, from the chief ray in the image | fields (0, 0) and (0, 0.1) | 600 | mm | 1 | printed | system parameters |
| f2 | focal length, from the chief ray in the image | fields (0, 0) and (0.1, 0) | 600 | mm | 1 | printed | system parameters |

## Printed but not compared

- Spot diagram in FIG. 24. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer.
- The patent gives a shift in x and a turn about y for each mirror, with "same angle back after
  surface". So the turns are undone after each surface, but the shifts stay and add up. Read this
  way the light goes through the middle of every surface, and the focal length is 600 mm in both
  directions.
- The size of the pupil is 600 / 3 = 200 mm.
- The tables have a radius plus terms X2Y0 and X0Y2, which make the curvatures in x and y different.
- The wavelength does not matter, because there are only mirrors.
- Examples 1 to 4 of the patent are ordinary lenses with rotation symmetry. They are not in the
  LensAtlas yet.
