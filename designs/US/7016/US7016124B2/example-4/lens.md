# Folded camera lens with 5 freeform mirrors in one block, 44 x 34 degrees, entrance pupil 2.25 x 1.125 mm

- lens: US7016124B2/example-4
- source: US7016124B2
- example: numerical example 4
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
- Stop: surface 1, diameter 2.25 in x and 1.125 in y.
- Fields, field angle in deg as (x, y): (0, 0), (0, 21.93), (0, -21.93), (16.8, 0), (16.8, 21.93),
  (16.8, -21.93).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 6.5 | 1.53041 / 55.5 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -6.4166054 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 5.222365 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -6.2744939 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 5.4768168 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -4.1665363 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -2.44 | air | surface 8 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.002998 | -0.038688 | -0.046723 | -0.05047 | -0.039586 | -0.047578 | 0.043839 |
| x^0 y^2 | 0.073834 | -0.049179 | -0.050901 | -0.046798 | -0.02516 | -0.020317 | -0.060301 |
| x^2 y^1 |  | -1.439300E-04 | 0.0024797 | 3.434900E-04 | 0.0029549 | -5.621800E-04 |  |
| x^0 y^3 |  | -8.479900E-04 | -0.0010718 | 9.452700E-05 | 9.751500E-04 | -0.0022958 |  |
| x^4 y^0 | -0.0010466 | -3.067400E-05 | 4.012400E-04 | -1.548800E-04 | -0.0010757 | -1.841000E-04 | -4.480900E-04 |
| x^2 y^2 | -2.190900E-04 | -2.953900E-04 | -1.652000E-05 | -2.888400E-04 | -0.001727 | -1.310500E-04 | -0.003333 |
| x^0 y^4 | 0.008289 | -1.994000E-06 | -0.0022174 | -1.815500E-04 | -0.0011549 | -8.216200E-06 | -0.003049 |
| x^4 y^1 |  | 1.174000E-05 | 2.782300E-04 | -1.506500E-07 | -2.093200E-06 | 9.573400E-06 |  |
| x^2 y^3 |  | -7.957800E-06 | -1.608000E-04 | 6.538200E-07 | 8.315100E-05 | 3.723400E-05 |  |
| x^0 y^5 |  | 4.333200E-05 | -1.979200E-04 | 1.773400E-06 | 1.775700E-04 | 9.059700E-05 |  |
| x^6 y^0 | -8.709800E-05 | -1.572600E-06 | -1.933000E-05 | -1.658400E-06 | -1.920400E-06 | -6.731800E-06 | -1.458200E-04 |
| x^4 y^2 | 2.775300E-05 | -7.558700E-06 | 3.830800E-05 | -4.292600E-06 | -3.936000E-05 | -1.895300E-05 | -7.114000E-04 |
| x^2 y^4 | 1.405600E-04 | -9.665700E-06 | -4.319900E-05 | -3.918600E-06 | -8.196900E-05 | -1.266200E-05 | -0.0013495 |
| x^0 y^6 | -2.222100E-04 | 1.836400E-05 | -5.720600E-05 | -1.320900E-06 | -7.317600E-05 | -6.611900E-07 | -8.144600E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -23.513 | 0 | 0 | decenter first |
| 5 | 0 | -2.7918587 | 13.006 | 0 | 0 | decenter first |
| 7 | 0 | -3.86717 | 21.527 | 0 | 0 | decenter first |
| 9 | 0 | -1.6803648 | 9.19 | 0 | 0 | decenter first |
| 11 | 0 | -2.4593856 | 1.986 | 0 | 0 | decenter first |
| 13 | 0 | -1.6999927 | -22.196 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 21.93) and (0, -21.93) | 1.8 | mm | 0.036 | printed | size of the image surface in the text |
| x1 | half of the picture along x, x of the middle ray | field (16.8, 0) | 1.35 | mm | 0.063 | printed | size of the image surface in the text |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The angles are printed as turns from one surface to the next. The tilts here follow from the
  places of the surfaces with the law of reflection. The z axis of every second mirror points
  against the light.
- Check: rays were traced from points of a plane 1000 mm away to the image. They meet within
  0.0020 to 0.0046 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
