# Camera lens made of a freeform prism and a diffractive plate, f = 7 mm, f/5.6, example 5

- lens: US6466383B1/example-5
- source: US6466383B1
- example: Example 5, in text.md
- type: camera lens, freeform prism
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 7.0012
- f_number: 5.6
- half_field_deg: 26.6
- wavelength_um: 0.58756
- reading: AI

## Description

A flat camera lens by Olympus. A plastic prism with three freeform faces folds the light twice and
forms the picture. A thin plate with a diffractive pattern in front of the prism takes away the
color error that the prism alone would have.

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
- Entrance pupil diameter 1.25.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.58), (0, -16.58), (21.89, 0), (21.89,
  16.58), (21.89, -16.58).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop, surface 1 in the patent |
| 2 | even asphere | 187069.65 | 0 | 1001.0681 / -3.5 | diffractive surface as a thin layer of index 1001, surface 2 in the patent |
| 3 | sphere | infinity | 1.5 | 1.5254 / 55.8 | surface 3 in the patent |
| 4 | sphere | infinity | 0.43 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 1.2179165 | 1.5254 / 55.8 | surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -1.3619956 | mirror | mirror inside the prism, surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 2.6798015 | mirror | mirror inside the prism, surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 5.2739737 | air | surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity | 0.547207 | 1.5163 / 64.1 | surface 9 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 0.6954183 | air | surface 10 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -1 | -1.440500E-07 | -4.647300E-07 |

| term | surface 6 | surface 8 | surface 10 | surface 12 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0041263 | 0.0089471 | 0.028447 | 0.0089471 |
| x^0 y^2 | 0.011031 | 0.0053532 | 0.027227 | 0.0053532 |
| x^2 y^1 | -0.0041889 | -3.426900E-04 | -5.567400E-05 | -3.426900E-04 |
| x^0 y^3 | -0.0063731 | 5.018000E-04 | 0.0011471 | 5.018000E-04 |
| x^4 y^0 | 0.0015699 | 3.215100E-05 | -2.286800E-05 | 3.215100E-05 |
| x^2 y^2 | 0.0015682 | -3.571900E-04 | -3.921800E-04 | -3.571900E-04 |
| x^0 y^4 | -9.757700E-04 | -1.096500E-04 | -1.269900E-04 | -1.096500E-04 |
| x^4 y^1 | 5.055600E-05 | 5.055600E-05 | 5.055600E-05 | 5.055600E-05 |
| x^2 y^3 | 3.836800E-05 | 3.836800E-05 | 3.836800E-05 | 3.836800E-05 |
| x^0 y^5 | 5.807400E-06 | 5.807400E-06 | 5.807400E-06 | 5.807400E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -19.77 | 0 | 0 | decenter first |
| 7 | 0 | -0.8096785 | 65.45 | 0 | 0 | decenter first |
| 9 | 0 | 2.7417454 | 34.67 | 0 | 0 | decenter first |
| 11 | 0 | -1.4801568 | -34.67 | 0 | 0 | decenter first |
| 13 | 0 | 0.1191682 | 20.21 | 0 | 0 | decenter first |
| 15 | 0 | -0.0257772 | 0 | 0 | 0 | decenter first |
| 17 | 0 | -0.0373276 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_y | focal length in the section of the fold | y direction, near the middle ray | 7.0012 | mm | 0.03 | printed | list of f_1 after the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the image for all fields with the printed pupil. They meet within
  0.006 to 0.015 mm (rms diameter).
- The diffractive surface is printed the way of W. C. Sweatt: a very thin layer with the index
  1001.0681 and the Abbe number -3.5, one side aspheric and the other flat. It bends light like
  the real pattern.
- Focal length: the printed one is that of the section in which the prism is folded (y). In the
  other section it is 7.20 mm.
- F-number: focal length divided by the printed pupil diameter.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
