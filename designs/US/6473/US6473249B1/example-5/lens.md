# Folded eyepiece, one prism with three freeform mirrors, 22 mm

- lens: US6473249B1/example-5
- source: US6473249B1
- example: Example 5, in text.md
- type: eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 21.9
- half_field_deg: 11.6
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a small display in one block of plastic with five curved faces: the light goes in
through one, is reflected by three inside and goes out through the last one. The faces are tilted
and have no axis of symmetry, only a plane. By Olympus, from the patent "Prism optical system and
image pickup apparatus using the same".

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
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -2000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 9.55), (0, -9.55), (6.64, 0), (6.64, 9.55),
  (6.64, -9.55).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 17.89 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 6.5498947 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -10.513752 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -10.9127832 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 3.3021887 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 5.2463337 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.022399 | -0.0073049 | -0.011066 | -0.0067757 | 0.0014836 |
| x^0 y^2 | -0.0097715 | -0.0029821 | -0.003051 | 0.0042916 | 0.052545 |
| x^2 y^1 | 0.0010344 | 2.290200E-04 | -1.279500E-04 | -6.251800E-04 | -0.0034994 |
| x^0 y^3 | 6.276800E-04 | 1.792400E-05 | -1.310000E-04 | -4.174500E-05 | -1.187800E-05 |
| x^4 y^0 | -7.820200E-06 | -1.383600E-07 | 2.841600E-06 | 4.298300E-05 | 1.680500E-04 |
| x^2 y^2 | -8.918000E-05 | -6.675300E-06 | -6.005600E-06 | -4.390300E-05 | -2.777000E-04 |
| x^0 y^4 | 1.620000E-05 | -3.360000E-07 | -5.593800E-07 | -5.222600E-06 | 2.483900E-04 |
| x^4 y^1 | 1.109500E-05 | 2.232900E-07 | -6.934700E-07 | -1.433900E-06 | 3.437100E-05 |
| x^2 y^3 | -1.985000E-05 | -6.788700E-07 | 1.778700E-08 | -1.930100E-07 | 9.812100E-07 |
| x^0 y^5 | -2.909900E-06 | -3.819600E-08 | 2.433700E-08 | -1.283600E-07 | 2.304700E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0.68 | 0 | 0 | decenter first |
| 4 | 0 | 0.0477373 | 45.67 | 0 | 0 | decenter first |
| 6 | 0 | 10.9417649 | -87.44 | 0 | 0 | decenter first |
| 8 | 0 | 11.480177 | -3.91 | 0 | 0 | decenter first |
| 10 | 0 | 3.9810112 | -52.45 | 0 | 0 | decenter first |
| 12 | 0 | -0.2927156 | 3.19 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length in x | rays close to the middle ray | 21.8 | mm | 0.22 | printed | text, data of the example |
| fy | focal length in y | rays close to the middle ray | 22.0 | mm | 0.22 | printed | text, data of the example |
| height_x | image height in x | (6.64, 0) | 2.53 | mm | 0.05 | printed | text, data of the example |
| height_y | image height in y, mean of the two sides | (0, 9.55) and (0, -9.55) | 3.66 | mm | 0.05 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays with the printed aperture were traced to the image for all fields. They meet within
  0.003 to 0.015 mm (rms diameter).
- Two misprints: C_8 of surface 4 is printed as -1.2795E-03 and C_13 of surface 6 as -2.7770E-03.
  US6373645B1, a patent of the same family with the same tables, prints -1.2795E-04 and
  -2.7770E-04. With these the picture is sharp to 0.07 mm in the whole field, with the others the
  points at the edge are blurred by up to 1.6 mm.
- The patent traces this eyepiece backwards, from the eye to the display, and so does this file.
  The stop is the pupil of the eye. The distance of the object is negative, as printed: the eye
  sees a picture 2 m in front of it, so the light traced backwards from the eye runs together
  towards a point 2000 mm behind surface 1.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
