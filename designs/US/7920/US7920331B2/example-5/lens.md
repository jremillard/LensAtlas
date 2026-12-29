# Anamorphic converter for a projector, 4 elements, 1.32 times wider

- lens: US7920331B2/example-5
- source: US7920331B2
- example: example 5
- type: anamorphic converter
- elements: 4
- surfaces: XY polynomial
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

An attachment in front of a projection lens. It makes the picture 1.32 times wider and leaves the
height alone, for films in cinema format. All 4 lenses are plastic with a freeform face on both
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
- Stop: not given in the text. Use surface 8. The magnifications are those of the ray through its middle.
- Entrance pupil diameter: not given in the text. Use 10. No expected value depends on it.
- Fields, field angle in deg as (x, y): (0, 0), (8, 0), (16, 0), (22.9, 0), (0, 5), (0, 10).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- No image: the light leaves parallel.

| position | d4 |
|---|---|
| 1 | 5.853 |
| 2 | 5.595 |

The spaces d change with the position. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 4.000 | 1.49473 / 57.49 |  |
| 2 | XY polynomial | infinity | 9.031 | air |  |
| 3 | XY polynomial | infinity | 4.000 | 1.49473 / 57.49 |  |
| 4 | XY polynomial | infinity | d4 | air |  |
| 5 | XY polynomial | infinity | 10.021 | 1.49473 / 57.49 |  |
| 6 | XY polynomial | infinity | 0.458 | air |  |
| 7 | XY polynomial | infinity | 10.021 | 1.49473 / 57.49 |  |
| 8 | XY polynomial | infinity |  | air | the light leaves parallel |

Materials are index / Abbe number.

| term | surface 1 | surface 2 | surface 3 | surface 4 | surface 5 | surface 6 | surface 7 | surface 8 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -3.530748E-03 | 6.614460E-03 | -3.530748E-03 | 6.614460E-03 | 1.025555E-02 | 1.906804E-03 | 1.025555E-02 | 1.906804E-03 |
| x^0 y^2 | -4.931908E-04 | 1.652712E-03 | -4.931908E-04 | 1.652712E-03 | 7.087391E-03 | 5.136653E-03 | 7.087391E-03 | 5.136653E-03 |
| x^4 y^0 | 1.425678E-06 | -3.661180E-07 | 1.425678E-06 | -3.661180E-07 | 3.455135E-07 | 1.895986E-06 | 3.455135E-07 | 1.895986E-06 |
| x^2 y^2 | 3.964485E-06 | -1.674642E-06 | 3.964485E-06 | -1.674642E-06 | -1.136480E-05 | -7.257366E-06 | -1.136480E-05 | -7.257366E-06 |
| x^0 y^4 | 4.566714E-07 | -1.055380E-06 | 4.566714E-07 | -1.055380E-06 | -4.498568E-06 | -3.481275E-06 | -4.498568E-06 | -3.481275E-06 |
| x^6 y^0 | -1.205345E-09 | -2.511431E-09 | -1.205345E-09 | -2.511431E-09 | -4.258943E-09 | -4.136317E-09 | -4.258943E-09 | -4.136317E-09 |
| x^4 y^2 | -1.530756E-09 | 7.490583E-09 | -1.530756E-09 | 7.490583E-09 | 1.206093E-08 | 5.767525E-09 | 1.206093E-08 | 5.767525E-09 |
| x^2 y^4 | -8.625157E-10 | 7.144169E-09 | -8.625157E-10 | 7.144169E-09 | 2.066895E-08 | 1.663717E-08 | 2.066895E-08 | 1.663717E-08 |
| x^0 y^6 | 1.065552E-09 | 3.068445E-09 | 1.065552E-09 | 3.068445E-09 | 8.031849E-09 | 7.832034E-09 | 8.031849E-09 | 7.832034E-09 |
| x^8 y^0 | 9.461245E-13 | 6.258377E-12 | 9.461245E-13 | 6.258377E-12 | 1.453124E-11 | 1.391803E-11 | 1.453124E-11 | 1.391803E-11 |
| x^6 y^2 | 4.788716E-13 | -1.849145E-12 | 4.788716E-13 | -1.849145E-12 | 1.501857E-12 | 4.354951E-12 | 1.501857E-12 | 4.354951E-12 |
| x^4 y^4 | 5.634712E-14 | -1.109697E-11 | 5.634712E-14 | -1.109697E-11 | -1.694820E-11 | -1.008839E-11 | -1.694820E-11 | -1.008839E-11 |
| x^2 y^6 | -2.206920E-12 | -8.384216E-12 | -2.206920E-12 | -8.384216E-12 | -1.901812E-11 | -1.890671E-11 | -1.901812E-11 | -1.890671E-11 |
| x^0 y^8 | -5.552125E-13 | -1.411460E-12 | -5.552125E-13 | -1.411460E-12 | -4.496889E-12 | -5.621151E-12 | -4.496889E-12 | -5.621151E-12 |
| x^10 y^0 | -6.348835E-16 | -4.983491E-15 | -6.348835E-16 | -4.983491E-15 | -5.727138E-15 | -3.894713E-15 | -5.727138E-15 | -3.894713E-15 |
| x^8 y^2 | -8.312019E-16 | -3.663227E-15 | -8.312019E-16 | -3.663227E-15 | -1.770878E-16 | 2.017135E-15 | -1.770878E-16 | 2.017135E-15 |
| x^6 y^4 | 1.923639E-16 | 4.346210E-15 | 1.923639E-16 | 4.346210E-15 | 4.616795E-15 | 1.422484E-15 | 4.616795E-15 | 1.422484E-15 |
| x^4 y^6 | 7.854726E-16 | 4.636645E-15 | 7.854726E-16 | 4.636645E-15 | 6.296260E-15 | 4.319780E-15 | 6.296260E-15 | 4.319780E-15 |
| x^2 y^8 | 7.765458E-16 | 2.322459E-15 | 7.765458E-16 | 2.322459E-15 | 6.571761E-15 | 8.435191E-15 | 6.571761E-15 | 8.435191E-15 |
| x^0 y^10 | 4.398808E-17 | 1.150492E-16 | 4.398808E-17 | 1.150492E-16 | 7.174539E-16 | 1.326303E-15 | 7.174539E-16 | 1.326303E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx1 | angular magnification | in x, position 1 | 1.32 |  | 0.02 | printed | table 25, a/b |
| my1 | angular magnification | in y, position 1 | 1.00 |  | 0.01 | printed | table 25, b |
| mx2 | angular magnification | in x, position 2 | 1.32 |  | 0.02 | printed | table 25, a/b |
| my2 | angular magnification | in y, position 2 | 1.00 |  | 0.01 | printed | table 25, b |

## Printed but not compared

- The last distance of the table is 14.597 mm. It goes to the projection lens, which the patent does
  not give in numbers.
- The size and the distortion of the picture on the screen, table 25. They need the projection lens.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. A parallel beam 10 mm wide leaves parallel to 2.3 arcminutes on the axis and to 7 at 11.4
  deg in x.
- The patent prints the space that changes as a range, "from ... to ...", for focusing on screens at
  different distances. The two positions are its two ends.
- The field angles are not printed. They are chosen for the test. The magnification changes a little
  with the place where the ray crosses, because the converter is not perfectly afocal.
