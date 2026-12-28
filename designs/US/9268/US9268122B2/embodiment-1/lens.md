# Off-axis camera, mirrors, 3 elements, 94.09 mm, f/1.31

- lens: US9268122B2/embodiment-1
- source: US9268122B2
- example: embodiment 1 of the patent
- type: off-axis camera, mirrors
- elements: 3
- surfaces: freeform XY polynomial, mirror
- materials: mirror
- configurations: 1
- object: infinity
- focal_length_mm: 94.09
- f_number: 1.31
- half_field_deg: 15.62
- wavelength_um: 0.55
- reading: AI

## Description

An off-axis imaging system with three mirrors, of which at least two are XY polynomials, by Tsinghua
University, from the patent "Off-axial three-mirror optical system with freeform surfaces".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter 72.
- Fields, field angle in deg as (x, y): (0, -10), (6, -10), (12, -10).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -794.2319697 | -139.873 | mirror |  |
| 2 | XY polynomial | 257.9886841 | 84.992 | mirror | stop |
| 3 | XY polynomial | 386.6887801 | -85.414 | mirror | to the image |
| 4 | sphere | infinity |  |  | image |

| term | surface 1 | surface 2 | surface 3 |
|---|---|---|---|
| K | -7.45441151 | -0.34802184 | -19.29884842 |
| x^0 y^1 | 7.340832E-03 | -1.99697292E-01 | -8.4234843E-02 |
| x^2 y^0 | 1.1016E-04 | -3.296752E-03 | -4.737493E-03 |
| x^0 y^2 | -5.09972E-04 | -6.989087E-03 | -4.749666E-03 |
| x^2 y^1 | 5.5789531E-07 | -1.9538487E-06 | -1.2831834E-06 |
| x^0 y^3 | -6.1761984E-07 | -2.8779308E-05 | -3.4279386E-06 |
| x^4 y^0 | -2.7607128E-10 | -9.448786E-08 | -1.9965925E-08 |
| x^2 y^2 | -3.844617E-09 | -2.4621298E-07 | -2.858172E-08 |
| x^0 y^4 | 2.6788063E-09 | 2.7636424E-07 | 1.5682997E-07 |
| x^4 y^1 | -4.7744225E-12 | -7.4539496E-10 | -3.1135397E-11 |
| x^2 y^3 | 4.8865466E-12 | -2.7376614E-09 | -2.3756684E-10 |
| x^0 y^5 | -1.2584172E-11 | 1.1386414E-08 | 1.1136538E-09 |
| x^6 y^0 | -1.1562329E-14 | -9.1533262E-12 | -4.3993354E-12 |
| x^4 y^2 | 2.126875E-14 | -3.4125882E-11 | -1.089272E-11 |
| x^2 y^4 | -4.3909505E-16 | 4.5002836E-12 | -5.9049331E-12 |
| x^0 y^6 | 3.6354825E-14 | 2.5113825E-10 | 1.0527961E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | image shift in x of the chief ray of the central field over the change of the tangent of the x field angle, for small angles | 94.09 | mm | 0.376 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The mirrors share one axis and are used off axis by the field of -10 degrees in y.
- The patent does not say how the focal length of this off-axis system is defined. The definition here
  is a choice, and other ones differ by several percent.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- The description gives the distance between mirrors 1 and 2 once as 139.873 and once as 336.649. The
  claims have 139.873, and with this value the image is sharp.
- A second AI compared the numbers with the source and found no mistake.
