# Anamorphic converter for a projector, 2 elements, 1.32 times wider

- lens: US7920331B2/example-1
- source: US7920331B2
- example: example 1
- type: anamorphic converter
- elements: 2
- surfaces: XY polynomial
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

An attachment in front of a projection lens. It makes the picture 1.32 times wider and leaves the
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
| 1 | 19.236 |
| 2 | 16.932 |

The spaces d change with the position. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 7.000 | 1.49473 / 57.49 |  |
| 2 | XY polynomial | infinity | d2 | air |  |
| 3 | XY polynomial | infinity | 20.508 | 1.49473 / 57.49 |  |
| 4 | XY polynomial | infinity |  | air | the light leaves parallel |

Materials are index / Abbe number.

| term | surface 1 | surface 2 | surface 3 | surface 4 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -1.943344E-03 | 1.132826E-02 | 6.866045E-03 | -3.486188E-03 |
| x^0 y^2 | 9.925763E-04 | 4.060078E-03 | 6.572841E-03 | 3.881355E-03 |
| x^4 y^0 | -1.257815E-07 | -3.895234E-07 | -7.525939E-07 | -5.220196E-07 |
| x^2 y^2 | 3.856918E-07 | -8.923110E-07 | -1.403319E-06 | -6.274297E-07 |
| x^0 y^4 | 5.640731E-08 | -7.017507E-07 | -1.241459E-06 | -8.318319E-07 |
| x^6 y^0 | -1.290546E-10 | 4.241631E-10 | 3.216253E-10 | -7.711974E-11 |
| x^4 y^2 | -1.184835E-11 | 8.178567E-10 | 4.071477E-10 | 1.498138E-11 |
| x^2 y^4 | -3.130273E-11 | 6.540067E-10 | 5.374001E-10 | 1.215514E-10 |
| x^0 y^6 | 2.724290E-11 | 1.997841E-10 | 8.249068E-11 | 6.773887E-11 |
| x^8 y^0 | 7.190680E-14 | -4.019656E-14 | -9.606849E-14 | -5.495363E-13 |
| x^6 y^2 | -4.222214E-14 | -1.645730E-14 | 7.424190E-15 | 3.435953E-15 |
| x^4 y^4 | 1.296605E-13 | -1.746817E-14 | 3.807703E-13 | 2.257107E-13 |
| x^2 y^6 | 3.934338E-14 | -2.747695E-14 | -8.376686E-14 | -6.187276E-15 |
| x^0 y^8 | -1.767654E-15 | -2.858421E-14 | 2.478662E-14 | 2.232790E-14 |
| x^10 y^0 | 1.586722E-17 | 6.037693E-17 | -3.506641E-16 | 2.301613E-16 |
| x^8 y^2 | 1.232706E-17 | 1.582226E-16 | 2.077548E-16 | -3.214151E-17 |
| x^6 y^4 | -1.552810E-17 | 2.796974E-16 | -1.113148E-16 | 3.660804E-17 |
| x^4 y^6 | -2.105151E-17 | 1.695728E-16 | 1.088675E-16 | -6.780104E-17 |
| x^2 y^8 | -8.388042E-18 | -6.236075E-18 | 4.578180E-17 | 8.671107E-17 |
| x^0 y^10 | 3.526443E-19 | 6.400121E-18 | 2.516691E-18 | -1.119989E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx1 | angular magnification | in x, position 1 | 1.32 |  | 0.02 | printed | table 25, a/b |
| my1 | angular magnification | in y, position 1 | 1.00 |  | 0.01 | printed | table 25, b |
| mx2 | angular magnification | in x, position 2 | 1.32 |  | 0.02 | printed | table 25, a/b |
| my2 | angular magnification | in y, position 2 | 1.00 |  | 0.01 | printed | table 25, b |

## Printed but not compared

- The last distance of the table is 27.649 mm. It goes to the projection lens, which the patent does
  not give in numbers.
- The size and the distortion of the picture on the screen, table 25. They need the projection lens.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. A parallel beam 10 mm wide leaves parallel to 6.5 arcminutes on the axis and to 5 at 11.4
  deg in x.
- The patent prints the space that changes as a range, "from ... to ...", for focusing on screens at
  different distances. The two positions are its two ends.
- The field angles are not printed. They are chosen for the test. The magnification changes a little
  with the place where the ray crosses, because the converter is not perfectly afocal.
