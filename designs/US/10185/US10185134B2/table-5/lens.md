# Lens in the form of a ball with a negative lens in front, 190 degrees, for relay lenses behind it

- lens: US10185134B2/table-5
- source: US10185134B2
- example: Table 5 in text.md
- type: wide angle lens, ball lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: AI

## Description

A negative lens in front of a ball lens widens the field to 190 degrees. The image on a sphere is
picked up by several small relay lenses (table 7), each for one part of the field. By The Regents of
the University of California, from the patent "Total internal reflection aperture stop imaging".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given as one surface.
- F-number 2.5 (printed for the ball lens).
- Half field: 95 degrees.
- Image: surface 13, sphere with the radius -5.899.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.993 | 3.892 | 1.6483 / 33.76 | SF12, element 1, asphere |
| 2 | 21.551 | 0.01 | 1.56 / 43 | glue NOA61 |
| 3 | 21.541 | 1.563 | 1.6324 / 63.78 | LAFK60, element 2 |
| 4 | 5.914 | 3 | air |  |
| 5 | 2.723 | 1.571 | 1.7291 / 54.67 | LAK18, element 3 |
| 6 | 1.152 | 0.01 | 1.56 / 43 | glue NOA61 |
| 7 | 1.142 | 2.284 | 1.6073 / 58.81 | S-BSM2, element 4 |
| 8 | -1.142 | 0.01 | 1.56 / 43 | glue NOA61 |
| 9 | -1.152 | 1.523 | 1.6889 / 31.14 | SF8, element 5 |
| 10 | -2.675 | 0.913 | air |  |
| 11 | -3.588 | 1 | 1.8023 / 46.72 | LASFN6, element 6 |
| 12 | -4.954 | 1.311 | air | to the image |
| 13 | -5.899 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.2516 | -1.768E-06 | 2.772E-08 | -5.207E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object at infinity | 1.311 | mm | 0.05 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Rays at 0, 40, 60 and 80 degrees meet on the image sphere within 0.02 to 0.05 degrees.
- The table prints 0.01 for the glue layers and 1.311 for the last space (calculated 1.331).
- The table was read by an AI from the text of the patent and traced before it was taken.
