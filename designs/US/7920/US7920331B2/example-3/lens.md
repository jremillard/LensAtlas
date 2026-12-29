# Anamorphic converter for a projector, 2 elements, 1.25 times wider

- lens: US7920331B2/example-3
- source: US7920331B2
- example: example 3
- type: anamorphic converter
- elements: 2
- surfaces: XY polynomial
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

An attachment in front of a projection lens. It makes the picture 1.25 times wider and leaves the
height alone, for films in cinema format. All 2 lenses are plastic with a freeform face on both
sides. The system has no focal length: light that comes in parallel leaves parallel. By Konica
Minolta, from the patent "Anamorphic converter and image projection system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the screen to the projection lens, against the light. Thickness is the
  distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K. All radii are infinite here, so the polynomial is the whole surface. x is the direction of the
  width.
- Angular magnification: the tangent of the angle on the side of the screen, divided by the one on
  the side of the projection lens, for small angles.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 4. The magnifications are those of the ray through its middle.
- Entrance pupil diameter: not given in the text. Use 10. No expected value depends on it.
- Fields, field angle in deg as (x, y): (0, 0), (8, 0), (16, 0), (22.9, 0), (0, 5), (0, 10).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- No image: the light leaves parallel.

| position | d2 |
|---|---|
| 1 | 10.706 |
| 2 | 12.215 |

The spaces d change with the position. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 7.000 | 1.49473 / 57.49 |  |
| 2 | XY polynomial | infinity | d2 | air |  |
| 3 | XY polynomial | infinity | 24.142 | 1.49473 / 57.49 |  |
| 4 | XY polynomial | infinity |  | air | the light leaves parallel |

Materials are index / Abbe number.

| term | surface 1 | surface 2 | surface 3 | surface 4 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -1.672277E-03 | 1.400587E-02 | 9.882305E-03 | -3.234539E-03 |
| x^0 y^2 | 6.260497E-04 | 4.256755E-03 | 5.938837E-03 | 2.553655E-03 |
| x^4 y^0 | -1.339500E-07 | 3.559274E-07 | -4.498242E-07 | -9.596634E-07 |
| x^2 y^2 | 6.590616E-07 | -1.078169E-06 | -2.088254E-06 | -8.972771E-07 |
| x^0 y^4 | 5.934609E-08 | -8.737932E-07 | -1.217972E-06 | -5.475899E-07 |
| x^6 y^0 | -3.128392E-10 | -3.594195E-11 | 3.106319E-10 | 5.106466E-10 |
| x^4 y^2 | -2.435556E-10 | 8.279398E-10 | 4.146254E-10 | -6.546994E-11 |
| x^2 y^4 | -1.916708E-10 | 4.747596E-10 | 4.239305E-10 | 1.958361E-10 |
| x^0 y^6 | 3.023724E-11 | 2.229773E-10 | 8.928018E-11 | 3.190232E-11 |
| x^8 y^0 | 5.707404E-14 | -3.047024E-13 | -2.984861E-14 | -6.254351E-13 |
| x^6 y^2 | 4.814529E-16 | -2.573213E-13 | 2.929266E-14 | 7.900531E-14 |
| x^4 y^4 | 1.158579E-13 | -1.177521E-14 | 4.554651E-13 | 3.901724E-13 |
| x^2 y^6 | 5.315869E-14 | -1.044879E-13 | -1.603468E-13 | -2.408876E-13 |
| x^0 y^8 | 5.866402E-15 | -1.706519E-14 | 2.181745E-14 | -5.024936E-15 |
| x^10 y^0 | 1.846124E-17 | 4.006044E-17 | -3.019404E-16 | 1.427549E-16 |
| x^8 y^2 | 4.058610E-18 | 2.108103E-16 | 1.833154E-16 | 4.729782E-17 |
| x^6 y^4 | -4.387451E-18 | 2.057186E-16 | -9.402422E-17 | 1.703219E-16 |
| x^4 y^6 | 1.794467E-18 | 2.783634E-16 | 8.068224E-17 | -3.713462E-16 |
| x^2 y^8 | -1.844336E-17 | 4.007891E-17 | 1.195738E-16 | 2.873828E-16 |
| x^0 y^10 | 7.814252E-19 | 1.226626E-17 | -5.577950E-18 | -3.595249E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx1 | angular magnification | in x, position 1 | 1.25 |  | 0.02 | printed | table 25, a/b |
| my1 | angular magnification | in y, position 1 | 1.00 |  | 0.01 | printed | table 25, b |
| mx2 | angular magnification | in x, position 2 | 1.25 |  | 0.02 | printed | table 25, a/b |
| my2 | angular magnification | in y, position 2 | 1.00 |  | 0.01 | printed | table 25, b |

## Printed but not compared

- The last distance of the table is 32.452 mm. It goes to the projection lens, which the patent does
  not give in numbers.
- The size and the distortion of the picture on the screen, table 25. They need the projection lens.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. A parallel beam 10 mm wide leaves parallel to 3.0 arcminutes on the axis and to 10 at 11.4
  deg in x.
- The patent prints the space that changes as a range, "from ... to ...", for focusing on screens at
  different distances. The two positions are its two ends.
- The field angles are not printed. They are chosen for the test. The magnification changes a little
  with the place where the ray crosses, because the converter is not perfectly afocal.
