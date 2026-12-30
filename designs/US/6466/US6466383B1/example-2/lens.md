# Camera lens made of a freeform prism and a diffractive plate, f = 7.04 mm, f/5.6, example 2

- lens: US6466383B1/example-2
- source: US6466383B1
- example: Example 2, in text.md
- type: camera lens, freeform prism
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 7.0374
- f_number: 5.63
- half_field_deg: 26.6
- wavelength_um: 0.58756
- reading: AI

## Description

A flat camera lens by Olympus. A plastic prism with three freeform faces folds the light twice and
forms the picture. A thin plate with a diffractive pattern behind the prism takes away the color
error that the prism alone would have.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 1.25.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.58), (0, -16.58), (21.89, 0), (21.89,
  16.58), (21.89, -16.58).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.51 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 1.8752535 | 1.5254 / 55.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -1.8622432 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 3.2017376 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 1.874694 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | even asphere | 167947.12 | 0 | 1001.0681 / -3.5 | diffractive surface as a thin layer of index 1001, surface 6 in the patent |
| 12 | sphere | infinity | 1.4955226 | 1.5254 / 55.8 | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity | 1.6030609 | air | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 0.550147 | 1.5163 / 64.1 | surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity | 0.6955894 | air | surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -1 | 2.835500E-07 | -2.052400E-08 |

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.032473 | 0.003724 | 0.022177 | 0.003724 |
| x^0 y^2 | 0.032306 | 0.0024489 | 0.020535 | 0.0024489 |
| x^2 y^1 | -0.0033937 | 6.356500E-04 | 9.121800E-04 | 6.356500E-04 |
| x^0 y^3 | -0.0027291 | 7.789200E-04 | 0.0017442 | 7.789200E-04 |
| x^4 y^0 | 7.640600E-04 | -3.085100E-04 | -2.077600E-04 | -3.085100E-04 |
| x^2 y^2 | -2.626900E-04 | -3.367800E-04 | -4.635700E-04 | -3.367800E-04 |
| x^0 y^4 | -0.0015664 | -1.238500E-04 | -1.937900E-04 | -1.238500E-04 |
| x^4 y^1 | 4.068700E-05 | 4.068700E-05 | 4.068700E-05 | 4.068700E-05 |
| x^2 y^3 | 1.267400E-05 | 1.267400E-05 | 1.267400E-05 | 1.267400E-05 |
| x^0 y^5 | 6.185800E-06 | 6.185800E-06 | 6.185800E-06 | 6.185800E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -21.22 | 0 | 0 | decenter first |
| 4 | 0 | -0.6959341 | 66.83 | 0 | 0 | decenter first |
| 6 | 0 | 2.8865464 | 35.93 | 0 | 0 | decenter first |
| 8 | 0 | -1.2445787 | -35.93 | 0 | 0 | decenter first |
| 10 | 0 | 1.2574667 | 25.76 | 0 | 0 | decenter first |
| 13 | 0 | -0.0714994 | 0 | 0 | 0 | decenter first |
| 15 | 0 | -0.0655409 | 0 | 0 | 0 | decenter first |
| 17 | 0 | -0.0271712 | 0 | 0 | 0 | decenter first |
| 19 | 0 | -0.033991 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_y | focal length in the section of the fold | y direction, near the middle ray | 7.0374 | mm | 0.03 | printed | list of f_1 after the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the image for all fields with the printed pupil. They meet within
  0.002 to 0.010 mm (rms diameter).
- The diffractive surface is printed the way of W. C. Sweatt: a very thin layer with the index
  1001.0681 and the Abbe number -3.5, one side aspheric and the other flat. It bends light like
  the real pattern.
- Focal length: the printed one is that of the section in which the prism is folded (y). In the
  other section it is 7.24 mm.
- The coefficient C_19 of the second surface is printed as 1.2674 x 10 without its power. The
  third surface has 1.2674 x 10^-5 in the same place, so -5 is used.
- F-number: focal length divided by the printed pupil diameter.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
