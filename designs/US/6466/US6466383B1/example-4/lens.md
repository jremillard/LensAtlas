# Camera lens made of a freeform prism and a diffractive plate, f = 7.09 mm, f/4.1, example 4

- lens: US6466383B1/example-4
- source: US6466383B1
- example: Example 4, in text.md
- type: camera lens, freeform prism
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 7.0922
- f_number: 4.05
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

- Object at a distance of 120 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 1.75.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.58), (0, -16.58), (21.89, 0), (21.89,
  16.58), (21.89, -16.58).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.82 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 2.2974853 | 1.5254 / 55.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -1.865964 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 3.7409689 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 1.3484159 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | even asphere | 152047.24 | 0 | 1001.0681 / -3.5 | diffractive surface as a thin layer of index 1001, surface 6 in the patent |
| 12 | sphere | infinity | 1.5040068 | 1.5254 / 55.8 | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity | 2.1102958 | air | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 0.5559576 | 1.5168 / 64.1 | surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity | 0.6917291 | air | surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -1 | 1.627900E-07 | -1.220700E-08 |

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.03245 | 0.0048562 | 0.023554 | 0.0048562 |
| x^0 y^2 | 0.034473 | 0.0019144 | 0.022135 | 0.0019144 |
| x^2 y^1 | -0.0020879 | 8.754000E-04 | 7.472400E-04 | 8.754000E-04 |
| x^0 y^3 | -0.002823 | 8.304100E-04 | 0.0013652 | 8.304100E-04 |
| x^4 y^0 | 2.841100E-04 | -2.203800E-04 | -1.242200E-04 | -2.203800E-04 |
| x^2 y^2 | -2.458500E-04 | -2.460300E-04 | -2.762500E-04 | -2.460300E-04 |
| x^0 y^4 | -0.001235 | -9.512800E-05 | -1.356800E-04 | -9.512800E-05 |
| x^4 y^1 | 1.750400E-05 | 1.750400E-05 | 1.750400E-05 | 1.750400E-05 |
| x^2 y^3 | 1.095000E-05 | 1.095000E-05 | 1.095000E-05 | 1.095000E-05 |
| x^0 y^5 | 3.264000E-06 | 3.264000E-06 | 3.264000E-06 | 3.264000E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -19.94 | 0 | 0 | decenter first |
| 4 | 0 | -1.290915 | 66.09 | 0 | 0 | decenter first |
| 6 | 0 | 3.817051 | 35.65 | 0 | 0 | decenter first |
| 8 | 0 | -2.0141627 | -35.65 | 0 | 0 | decenter first |
| 10 | 0 | 2.5873103 | 23.32 | 0 | 0 | decenter first |
| 13 | 0 | -0.0613481 | 0 | 0 | 0 | decenter first |
| 15 | 0 | -0.0961849 | 0 | 0 | 0 | decenter first |
| 17 | 0 | -0.0266667 | 0 | 0 | 0 | decenter first |
| 19 | 0 | -0.0347979 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_y | focal length in the section of the fold | y direction, near the middle ray | 7.0922 | mm | 0.03 | printed | list of f_1 after the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the image for all fields with the printed pupil. They meet within
  0.004 to 0.015 mm (rms diameter).
- The diffractive surface is printed the way of W. C. Sweatt: a very thin layer with the index
  1001.0681 and the Abbe number -3.5, one side aspheric and the other flat. It bends light like
  the real pattern.
- Focal length: the printed one is that of the section in which the prism is folded (y). In the
  other section it is 7.33 mm.
- F-number: focal length divided by the printed pupil diameter.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
