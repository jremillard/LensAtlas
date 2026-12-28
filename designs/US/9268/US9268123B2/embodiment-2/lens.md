# Off-axis camera, mirrors, 3 elements, 94.71 mm, f/1.48

- lens: US9268123B2/embodiment-2
- source: US9268123B2
- example: embodiment 2 of the patent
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
| 1 | XY polynomial | infinity | -169.524 | mirror |  |
| 2 | XY polynomial | -183.7414537 | 166.524 | mirror | stop |
| 3 | XY polynomial | -188.7144601 | -163.657 | mirror | to the image |
| 4 | sphere | infinity |  |  | image |

| term | surface 1 | surface 2 | surface 3 |
|---|---|---|---|
| K | 0 | 3.600757791 | -0.192915447 |
| x^0 y^1 | -5.364677289E-02 | -9.014206275E-02 | -6.673790345E-02 |
| x^2 y^0 | -2.802389614E-04 | 5.974521478E-04 | 3.181341995E-04 |
| x^0 y^2 | -4.917279604E-04 | 3.781771968E-05 | 2.685200967E-04 |
| x^2 y^1 | -2.743858983E-07 | -6.5388532E-06 | -8.674466513E-07 |
| x^0 y^3 | 3.731785913E-07 | -2.99935307E-06 | -6.837474152E-07 |
| x^4 y^0 | -8.176179189E-10 | 6.461501718E-09 | 8.911014429E-11 |
| x^2 y^2 | -1.230682638E-09 | -2.122881499E-08 | -4.855329097E-10 |
| x^0 y^4 | -8.89269268E-10 | -3.237190787E-08 | -6.38227215E-10 |
| x^4 y^1 | 6.549420181E-35 | -6.61169757E-10 | -1.294202378E-11 |
| x^2 y^3 | 5.584623337E-34 | -1.127245302E-09 | -2.407155556E-11 |
| x^0 y^5 | 0 | -4.249403507E-10 | -9.626719602E-12 |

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
