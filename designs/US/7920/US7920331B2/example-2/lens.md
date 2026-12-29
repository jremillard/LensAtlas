# Anamorphic converter for a projector, 2 elements, 1.32 times wider

- lens: US7920331B2/example-2
- source: US7920331B2
- example: example 2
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
| 1 | 16.158 |
| 2 | 15.998 |

The spaces d change with the position. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 7.000 | 1.49473 / 57.49 |  |
| 2 | XY polynomial | infinity | d2 | air |  |
| 3 | XY polynomial | infinity | 21.203 | 1.49473 / 57.49 |  |
| 4 | XY polynomial | infinity |  | air | the light leaves parallel |

Materials are index / Abbe number.

| term | surface 1 | surface 2 | surface 3 | surface 4 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -1.933302E-03 | 1.252159E-02 | 7.103753E-03 | -4.265163E-03 |
| x^0 y^2 | 1.202695E-03 | 3.887520E-03 | 5.247594E-03 | 2.787663E-03 |
| x^4 y^0 | -1.117856E-07 | 3.464907E-07 | -6.817578E-07 | -1.012260E-06 |
| x^2 y^2 | 3.961666E-07 | -2.574328E-07 | -1.260613E-06 | -1.023384E-06 |
| x^0 y^4 | -2.433002E-07 | -7.374398E-07 | -7.619402E-07 | -4.523931E-07 |
| x^6 y^0 | -1.177181E-10 | 7.374223E-10 | 2.926628E-10 | -1.062535E-10 |
| x^4 y^2 | -2.525743E-11 | 1.036757E-09 | 4.602380E-10 | -2.281568E-10 |
| x^2 y^4 | -7.105531E-11 | 1.217818E-10 | 6.307753E-10 | 1.088071E-09 |
| x^0 y^6 | 8.251572E-11 | 1.905983E-10 | 2.790748E-10 | 3.867857E-10 |
| x^8 y^0 | 8.221467E-14 | 1.229071E-13 | -1.093076E-13 | -5.866742E-13 |
| x^6 y^2 | -4.810689E-14 | 2.263457E-13 | 1.609431E-14 | 1.004766E-13 |
| x^4 y^4 | 1.595327E-13 | -2.750970E-13 | 3.100861E-13 | 4.712355E-13 |
| x^2 y^6 | -5.241358E-15 | -2.106994E-13 | -9.596082E-13 | -1.982188E-12 |
| x^0 y^8 | -1.809804E-14 | -1.015688E-14 | 3.847185E-14 | 4.520099E-14 |
| x^10 y^0 | 2.225788E-17 | 8.233313E-17 | -3.634102E-16 | 1.984214E-16 |
| x^8 y^2 | 1.929285E-17 | 2.487484E-16 | 2.420992E-16 | -7.486689E-18 |
| x^6 y^4 | 1.990193E-17 | 9.063870E-17 | -3.231518E-16 | -1.671971E-16 |
| x^4 y^6 | -8.233382E-17 | 8.155000E-17 | -2.991517E-16 | -6.411243E-17 |
| x^2 y^8 | 3.211284E-17 | 1.240118E-16 | 2.428876E-16 | 4.360709E-16 |
| x^0 y^10 | -4.837119E-19 | 5.172677E-18 | 5.670353E-17 | 7.309614E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx1 | angular magnification | in x, position 1 | 1.32 |  | 0.02 | printed | table 25, a/b |
| mx2 | angular magnification | in x, position 2 | 1.32 |  | 0.02 | printed | table 25, a/b |

## Printed but not compared

- The last distance of the table is 32.726 mm. It goes to the projection lens, which the patent does
  not give in numbers.
- The size and the distortion of the picture on the screen, table 25. They need the projection lens.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. A parallel beam 10 mm wide leaves parallel to 1.9 arcminutes on the axis and to 5 at 11.4
  deg in x.
- The patent prints the space that changes as a range, "from ... to ...", for focusing on screens at
  different distances. The two positions are its two ends.
- Table 25 prints the magnifications 1.19 in x and 0.90 in y for this example. The converter alone
  gives 1.32 and 1.00, so these two include a change of the projection lens. Only their ratio, 1.32,
  is compared.
- The field angles are not printed. They are chosen for the test. The magnification changes a little
  with the place where the ray crosses, because the converter is not perfectly afocal.
