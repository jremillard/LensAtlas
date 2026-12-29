# Anamorphic converter for a projector, 6 elements, 1.75 times wider

- lens: US7920331B2/example-6
- source: US7920331B2
- example: example 6
- type: anamorphic converter
- elements: 6
- surfaces: XY polynomial
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

An attachment in front of a projection lens. It makes the picture 1.75 times wider and leaves the
height alone, for films in cinema format. All 6 lenses are plastic with a freeform face on both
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
- Stop: not given in the text. Use surface 12. The magnifications are those of the ray through its middle.
- Entrance pupil diameter: not given in the text. Use 10. No expected value depends on it.
- Fields, field angle in deg as (x, y): (0, 0), (6, 0), (12, 0), (16, 0), (0, 5), (0, 10).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- No image: the light leaves parallel.

| position | d10 |
|---|---|
| 1 | 14.617 |
| 2 | 13.724 |

The spaces d change with the position. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 8.000 | 1.49473 / 57.49 |  |
| 2 | XY polynomial | infinity | 16.713 | air |  |
| 3 | XY polynomial | infinity | 8.000 | 1.49473 / 57.49 |  |
| 4 | XY polynomial | infinity | 14.617 | air |  |
| 5 | XY polynomial | infinity | 22.335 | 1.49473 / 57.49 |  |
| 6 | XY polynomial | infinity | 12.933 | air |  |
| 7 | XY polynomial | infinity | 8.000 | 1.49473 / 57.49 |  |
| 8 | XY polynomial | infinity | 16.713 | air |  |
| 9 | XY polynomial | infinity | 8.000 | 1.49473 / 57.49 |  |
| 10 | XY polynomial | infinity | d10 | air |  |
| 11 | XY polynomial | infinity | 22.335 | 1.49473 / 57.49 |  |
| 12 | XY polynomial | infinity |  | air | the light leaves parallel |

Materials are index / Abbe number.

| term | surface 1 | surface 2 | surface 3 | surface 4 | surface 5 | surface 6 | surface 7 | surface 8 | surface 9 | surface 10 | surface 11 | surface 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 2.229880E-03 | 9.060652E-03 | 2.229880E-03 | 9.060652E-03 | 1.102718E-02 | 2.667102E-04 | 2.229880E-03 | 9.060652E-03 | 2.229880E-03 | 9.060652E-03 | 1.102718E-02 | 2.667102E-04 |
| x^0 y^2 | 5.157195E-05 | 1.065157E-03 | 5.157195E-05 | 1.065157E-03 | 5.185555E-03 | 3.399886E-03 | 5.157195E-05 | 1.065157E-03 | 5.157195E-05 | 1.065157E-03 | 5.185555E-03 | 3.399886E-03 |
| x^4 y^0 | -2.152773E-06 | -2.722586E-06 | -2.152773E-06 | -2.722586E-06 | -4.068691E-07 | 3.410407E-07 | -2.152773E-06 | -2.722586E-06 | -2.152773E-06 | -2.722586E-06 | -4.068691E-07 | 3.410407E-07 |
| x^2 y^2 | 3.772447E-07 | -3.260087E-07 | 3.772447E-07 | -3.260087E-07 | -1.648851E-06 | -7.177050E-07 | 3.772447E-07 | -3.260087E-07 | 3.772447E-07 | -3.260087E-07 | -1.648851E-06 | -7.177050E-07 |
| x^0 y^4 | 4.134845E-08 | -1.076029E-07 | 4.134845E-08 | -1.076029E-07 | -4.460290E-07 | -2.409701E-07 | 4.134845E-08 | -1.076029E-07 | 4.134845E-08 | -1.076029E-07 | -4.460290E-07 | -2.409701E-07 |
| x^6 y^0 | 1.523951E-09 | 1.707552E-09 | 1.523951E-09 | 1.707552E-09 | -1.184270E-10 | -9.095976E-10 | 1.523951E-09 | 1.707552E-09 | 1.523951E-09 | 1.707552E-09 | -1.184270E-10 | -9.095976E-10 |
| x^4 y^2 | -5.710636E-11 | 2.495853E-10 | -5.710636E-11 | 2.495853E-10 | 5.318339E-10 | 1.264009E-10 | -5.710636E-11 | 2.495853E-10 | -5.710636E-11 | 2.495853E-10 | 5.318339E-10 | 1.264009E-10 |
| x^2 y^4 | 5.273098E-12 | 2.672362E-10 | 5.273098E-12 | 2.672362E-10 | 6.798581E-10 | 3.259864E-10 | 5.273098E-12 | 2.672362E-10 | 5.273098E-12 | 2.672362E-10 | 6.798581E-10 | 3.259864E-10 |
| x^0 y^6 | 3.737430E-11 | 8.978975E-11 | 3.737430E-11 | 8.978975E-11 | 2.374688E-10 | 1.983988E-10 | 3.737430E-11 | 8.978975E-11 | 3.737430E-11 | 8.978975E-11 | 2.374688E-10 | 1.983988E-10 |
| x^8 y^0 | -3.357770E-13 | 1.378187E-13 | -3.357770E-13 | 1.378187E-13 | 3.768421E-14 | 1.336901E-13 | -3.357770E-13 | 1.378187E-13 | -3.357770E-13 | 1.378187E-13 | 3.768421E-14 | 1.336901E-13 |
| x^6 y^2 | 1.396794E-14 | -2.140629E-14 | 1.396794E-14 | -2.140629E-14 | -6.707450E-14 | -1.879249E-15 | 1.396794E-14 | -2.140629E-14 | 1.396794E-14 | -2.140629E-14 | -6.707450E-14 | -1.879249E-15 |
| x^4 y^4 | -6.910558E-15 | -9.701452E-14 | -6.910558E-15 | -9.701452E-14 | -1.400255E-13 | -2.232663E-14 | -6.910558E-15 | -9.701452E-14 | -6.910558E-15 | -9.701452E-14 | -1.400255E-13 | -2.232663E-14 |
| x^2 y^6 | -2.004894E-14 | -6.461690E-14 | -2.004894E-14 | -6.461690E-14 | -1.358929E-13 | -1.221094E-13 | -2.004894E-14 | -6.461690E-14 | -2.004894E-14 | -6.461690E-14 | -1.358929E-13 | -1.221094E-13 |
| x^0 y^8 | -5.631483E-15 | -1.158794E-14 | -5.631483E-15 | -1.158794E-14 | -3.662116E-14 | -5.410320E-14 | -5.631483E-15 | -1.158794E-14 | -5.631483E-15 | -1.158794E-14 | -3.662116E-14 | -5.410320E-14 |
| x^10 y^0 | -3.918257E-18 | -2.215509E-16 | -3.918257E-18 | -2.215509E-16 | -1.642180E-17 | -2.720503E-18 | -3.918257E-18 | -2.215509E-16 | -3.918257E-18 | -2.215509E-16 | -1.642180E-17 | -2.720503E-18 |
| x^8 y^2 | -5.495264E-18 | -7.225207E-18 | -5.495264E-18 | -7.225207E-18 | 7.438953E-19 | 1.155237E-18 | -5.495264E-18 | -7.225207E-18 | -5.495264E-18 | -7.225207E-18 | 7.438953E-19 | 1.155237E-18 |
| x^6 y^4 | 2.513938E-18 | 1.683071E-17 | 2.513938E-18 | 1.683071E-17 | 2.361346E-17 | 8.583463E-18 | 2.513938E-18 | 1.683071E-17 | 2.513938E-18 | 1.683071E-17 | 2.361346E-17 | 8.583463E-18 |
| x^4 y^6 | 2.676607E-18 | 9.153619E-18 | 2.676607E-18 | 9.153619E-18 | 2.013484E-17 | 1.470754E-17 | 2.676607E-18 | 9.153619E-18 | 2.676607E-18 | 9.153619E-18 | 2.013484E-17 | 1.470754E-17 |
| x^2 y^8 | 1.576697E-18 | 3.613933E-18 | 1.576697E-18 | 3.613933E-18 | 1.158462E-17 | 2.004746E-17 | 1.576697E-18 | 3.613933E-18 | 1.576697E-18 | 3.613933E-18 | 1.158462E-17 | 2.004746E-17 |
| x^0 y^10 | 8.504008E-20 | 1.405042E-19 | 8.504008E-20 | 1.405042E-19 | 2.062915E-18 | 6.603190E-18 | 8.504008E-20 | 1.405042E-19 | 8.504008E-20 | 1.405042E-19 | 2.062915E-18 | 6.603190E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx1 | angular magnification | in x, position 1 | 1.75 |  | 0.02 | printed | table 25, a/b |
| my1 | angular magnification | in y, position 1 | 1.00 |  | 0.01 | printed | table 25, b |
| mx2 | angular magnification | in x, position 2 | 1.75 |  | 0.02 | printed | table 25, a/b |
| my2 | angular magnification | in y, position 2 | 1.00 |  | 0.01 | printed | table 25, b |

## Printed but not compared

- The last distance of the table is 12.135 mm. It goes to the projection lens, which the patent does
  not give in numbers.
- The size and the distortion of the picture on the screen, table 25. They need the projection lens.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. A parallel beam 10 mm wide leaves parallel to 4.8 arcminutes on the axis and to 6 at 8.4
  deg in x.
- The patent prints the space that changes as a range, "from ... to ...", for focusing on screens at
  different distances. The two positions are its two ends.
- The field angles are not printed. They are chosen for the test. The magnification changes a little
  with the place where the ray crosses, because the converter is not perfectly afocal.
