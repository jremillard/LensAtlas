# Anamorphic converter for a projector, 3 elements, 1.32 times wider

- lens: US7920331B2/example-4
- source: US7920331B2
- example: example 4
- type: anamorphic converter
- elements: 3
- surfaces: XY polynomial
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

An attachment in front of a projection lens. It makes the picture 1.32 times wider and leaves the
height alone, for films in cinema format. All 3 lenses are plastic with a freeform face on both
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
- Stop: not given in the text. Use surface 6. The magnifications are those of the ray through its middle.
- Entrance pupil diameter: not given in the text. Use 10. No expected value depends on it.
- Fields, field angle in deg as (x, y): (0, 0), (8, 0), (16, 0), (22.9, 0), (0, 5), (0, 10).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- No image: the light leaves parallel.

| position | d4 |
|---|---|
| 1 | 6.597 |
| 2 | 6.286 |

The spaces d change with the position. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 4.000 | 1.49473 / 57.49 |  |
| 2 | XY polynomial | infinity | 8.614 | air |  |
| 3 | XY polynomial | infinity | 4.000 | 1.49473 / 57.49 |  |
| 4 | XY polynomial | infinity | d4 | air |  |
| 5 | XY polynomial | infinity | 13.500 | 1.49473 / 57.49 |  |
| 6 | XY polynomial | infinity |  | air | the light leaves parallel |

Materials are index / Abbe number.

| term | surface 1 | surface 2 | surface 3 | surface 4 | surface 5 | surface 6 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -2.356881E-03 | 8.891456E-03 | -2.356881E-03 | 8.891456E-03 | 1.614659E-02 | -2.245678E-03 |
| x^0 y^2 | 6.349380E-05 | 2.475331E-03 | 6.349380E-05 | 2.475331E-03 | 1.074673E-02 | 6.476960E-03 |
| x^4 y^0 | 1.807559E-06 | -1.076302E-06 | 1.807559E-06 | -1.076302E-06 | -4.253173E-06 | 8.785822E-07 |
| x^2 y^2 | 3.677258E-06 | -2.285093E-06 | 3.677258E-06 | -2.285093E-06 | -1.391280E-05 | -5.152622E-06 |
| x^0 y^4 | 5.196552E-07 | -8.214859E-07 | 5.196552E-07 | -8.214859E-07 | -3.645744E-06 | -1.613193E-06 |
| x^6 y^0 | -1.587371E-09 | -1.950396E-09 | -1.587371E-09 | -1.950396E-09 | -4.057286E-09 | -5.676172E-09 |
| x^4 y^2 | -2.481875E-09 | 6.774699E-09 | -2.481875E-09 | 6.774699E-09 | 1.634576E-08 | 4.483517E-09 |
| x^2 y^4 | 2.686351E-10 | 8.073695E-09 | 2.686351E-10 | 8.073695E-09 | 2.062071E-08 | 1.125622E-08 |
| x^0 y^6 | 1.406579E-09 | 3.244818E-09 | 1.406579E-09 | 3.244818E-09 | 7.533417E-09 | 6.440421E-09 |
| x^8 y^0 | 9.974427E-13 | 6.222817E-12 | 9.974427E-13 | 6.222817E-12 | 1.249979E-11 | 1.136955E-11 |
| x^6 y^2 | 1.709176E-12 | -2.888118E-12 | 1.709176E-12 | -2.888118E-12 | -7.223406E-12 | -5.484607E-13 |
| x^4 y^4 | -1.514383E-12 | -1.295350E-11 | -1.514383E-12 | -1.295350E-11 | -1.832160E-11 | -2.823104E-12 |
| x^2 y^6 | -2.635701E-12 | -8.098430E-12 | -2.635701E-12 | -8.098430E-12 | -1.734533E-11 | -1.568654E-11 |
| x^0 y^8 | -6.810589E-13 | -1.447584E-12 | -6.810589E-13 | -1.447584E-12 | -4.661802E-12 | -6.942138E-12 |
| x^10 y^0 | -5.962668E-16 | -5.537902E-15 | -5.962668E-16 | -5.537902E-15 | -3.688257E-15 | -2.246672E-15 |
| x^8 y^2 | -1.215216E-15 | -2.524606E-15 | -1.215216E-15 | -2.524606E-15 | 2.407385E-15 | 1.760227E-15 |
| x^6 y^4 | 8.416018E-16 | 5.470221E-15 | 8.416018E-16 | 5.470221E-15 | 1.264633E-14 | 3.741016E-15 |
| x^4 y^6 | 1.058775E-15 | 4.776882E-15 | 1.058775E-15 | 4.776882E-15 | 1.060333E-14 | 7.287904E-15 |
| x^2 y^8 | 7.810172E-16 | 1.920134E-15 | 7.810172E-16 | 1.920134E-15 | 6.069414E-15 | 1.017520E-14 |
| x^0 y^10 | 4.133716E-17 | 6.743182E-17 | 4.133716E-17 | 6.743182E-17 | 1.106937E-15 | 3.353313E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx1 | angular magnification | in x, position 1 | 1.32 |  | 0.02 | printed | table 25, a/b |
| my1 | angular magnification | in y, position 1 | 1.00 |  | 0.01 | printed | table 25, b |
| mx2 | angular magnification | in x, position 2 | 1.32 |  | 0.02 | printed | table 25, a/b |
| my2 | angular magnification | in y, position 2 | 1.00 |  | 0.01 | printed | table 25, b |

## Printed but not compared

- The last distance of the table is 15.681 mm. It goes to the projection lens, which the patent does
  not give in numbers.
- The size and the distortion of the picture on the screen, table 25. They need the projection lens.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. A parallel beam 10 mm wide leaves parallel to 2.9 arcminutes on the axis and to 12 at 11.4
  deg in x.
- The patent prints the space that changes as a range, "from ... to ...", for focusing on screens at
  different distances. The two positions are its two ends.
- The field angles are not printed. They are chosen for the test. The magnification changes a little
  with the place where the ray crosses, because the converter is not perfectly afocal.
