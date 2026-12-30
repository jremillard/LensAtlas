# Folded camera lens with 5 freeform mirrors in one block, 44 x 34 degrees, entrance pupil 2.25 x 0.5625 mm

- lens: US7016124B2/example-5
- source: US7016124B2
- example: numerical example 5
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 26.7
- wavelength_um: 0.55
- reading: AI

## Description

A camera lens in one block. The light goes in through a front face, is thrown to and fro by five
curved mirrors inside, and goes out through a last face. The mirrors are tilted and have no axis
of symmetry, only a plane. The opening is narrower in one direction, which makes the block
smaller. By Canon, from the patent "Image-formation optical system and optical apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the places Y, Z of the surfaces and angles from one surface to the next. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 1, diameter 2.25 in x and 0.5625 in y.
- Fields, field angle in deg as (x, y): (0, 0), (0, 21.93), (0, -21.93), (16.8, 0), (16.8, 21.93),
  (16.8, -21.93).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 3.5 | 1.53041 / 55.5 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -3.750433 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 3.4189821 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -3.8051261 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 3.3934538 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -2.7181927 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -4.9 | air | surface 8 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.045492 | -0.051119 | -0.04841 | -0.074774 | -0.075 | -0.052599 | 0.075 |
| x^0 y^2 | 0.074157 | -0.075 | -0.014528 | -0.059767 | -0.016446 | -0.013906 | 0.075 |
| x^2 y^1 |  | 0.0067277 | 6.276900E-04 | 0.0017832 | 0.015627 | 0.0041726 |  |
| x^0 y^3 |  | -0.0065903 | -0.0018996 | -4.504500E-04 | 1.807300E-04 | -0.0043973 |  |
| x^4 y^0 | 0.0038284 | 7.289900E-04 | -0.0023298 | -8.346500E-04 | -0.0055919 | 3.909400E-04 | 0.0033842 |
| x^2 y^2 | 0.0062179 | 0.0043932 | 5.228500E-04 | -8.439000E-04 | -0.0059695 | -2.274400E-04 | 0.013895 |
| x^0 y^4 | -0.026406 | -0.0039679 | -7.647400E-04 | -5.476600E-04 | -0.0010377 | -6.254900E-04 | -0.013451 |
| x^4 y^1 |  | -2.560300E-04 | -4.031200E-04 | 4.685600E-06 | 0.0032764 | -1.327700E-04 |  |
| x^2 y^3 |  | 6.026400E-04 | -8.218100E-04 | -1.293700E-06 | 7.404300E-04 | -4.158000E-05 |  |
| x^0 y^5 |  | 2.735500E-04 | -9.252900E-04 | -7.731600E-06 | 1.030600E-04 | 1.112500E-04 |  |
| x^6 y^0 | -3.571100E-04 | -4.125900E-05 | -6.574300E-04 | -1.409200E-05 | -9.442800E-04 | 2.672000E-06 | -2.769000E-04 |
| x^4 y^2 | 0.0018029 | -2.404900E-04 | 0.0011398 | -2.473600E-05 | -4.257500E-04 | 2.494900E-04 | -3.524900E-04 |
| x^2 y^4 | -0.007508 | 1.096100E-07 | -1.828100E-04 | -1.911500E-05 | -4.949700E-04 | -2.193800E-04 | -9.570500E-04 |
| x^0 y^6 | 0.0074282 | 5.980400E-04 | -6.729900E-04 | 7.459200E-06 | -1.104400E-04 | -7.862200E-05 | 2.145200E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -20.526 | 0 | 0 | decenter first |
| 5 | 0 | -1.4041198 | 10.914 | 0 | 0 | decenter first |
| 7 | 0 | -2.0902299 | 13.508 | 0 | 0 | decenter first |
| 9 | 0 | -1.2313874 | 14.119 | 0 | 0 | decenter first |
| 11 | 0 | -2.1246815 | 7.018 | 0 | 0 | decenter first |
| 13 | 0 | -1.2694206 | -25.033 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 21.93) and (0, -21.93) | 1.8 | mm | 0.036 | printed | size of the image surface in the text |
| x1 | half of the picture along x, x of the middle ray | field (16.8, 0) | 1.35 | mm | 0.084 | printed | size of the image surface in the text |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The angles are printed as turns from one surface to the next. The tilts here follow from the
  places of the surfaces with the law of reflection. The z axis of every second mirror points
  against the light.
- Check: rays were traced from points of a plane 1000 mm away to the image. They meet within
  0.0028 to 0.0073 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
