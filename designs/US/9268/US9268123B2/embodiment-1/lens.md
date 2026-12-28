# Off-axis camera, mirrors, 3 elements, 94.71 mm, f/1.48

- lens: US9268123B2/embodiment-1
- source: US9268123B2
- example: embodiment 1 of the patent
- type: off-axis camera, mirrors
- elements: 3
- surfaces: freeform XY polynomial, mirror
- materials: mirror
- configurations: 1
- object: infinity
- focal_length_mm: 94.71
- f_number: 1.48
- half_field_deg: 19.42
- wavelength_um: 10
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
- Entrance pupil diameter 64.
- Fields, field angle in deg as (x, y): (0, -14.5), (0, -10), (0, -19), (4, -14.5), (4, -10), (4,
  -19).
- Wavelengths: 10 um. The main one is 10 um.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | 100000 | -164.115 | mirror |  |
| 2 | XY polynomial | -178.3434038 | 166.115 | mirror | stop |
| 3 | XY polynomial | -144.0414309 | -162.385 | mirror | to the image |
| 4 | sphere | infinity |  |  | image |

| term | surface 1 | surface 2 | surface 3 |
|---|---|---|---|
| K | 0 | 3.771722555 | -0.571866727 |
| x^0 y^1 | -4.479404465E-02 | -9.495795402E-02 | -7.401456903E-02 |
| x^2 y^0 | -3.329547026E-04 | 5.206118939E-04 | 1.10993467E-03 |
| x^0 y^2 | -5.089175666E-04 | 8.321411971E-05 | 1.0745535E-03 |
| x^2 y^1 | -2.875421153E-07 | -7.590923035E-06 | -9.865942866E-07 |
| x^0 y^3 | 3.905997414E-07 | -3.672849665E-06 | -7.966880396E-07 |
| x^4 y^0 | -9.187067977E-10 | 9.194444332E-09 | 2.4670794544E-09 |
| x^2 y^2 | -1.386345655E-09 | -1.436477579E-08 | 4.29670106E-09 |
| x^0 y^4 | -9.59336907E-10 | -2.518497282E-08 | 1.670677609E-09 |
| x^4 y^1 | 3.312490128E-13 | -8.518009935E-10 | -1.72828948E-11 |
| x^2 y^3 | 1.068840597E-14 | -1.448729163E-09 | -3.271768197E-11 |
| x^0 y^5 | 2.981424695E-15 | -5.742544243E-10 | -1.448168246E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | image shift in x of the chief ray of the central field over the change of the tangent of the x field angle, for small angles | 94.71 | mm | 0.379 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- A ray trace gives a focal length of 95.5, which is 0.8% more than printed. The spots are no larger
  than diffraction allows, so the table is complete.
- The patent does not say how the focal length of this off-axis system is defined. The definition here
  is a choice, and other ones differ by several percent.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- A second AI compared the numbers with the source and corrected: the ray-traced
  focal length in these notes (95.5, not 95.4). The table and the other numbers agree.
