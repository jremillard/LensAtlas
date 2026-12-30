# Folded camera lens, one prism with three freeform mirrors, 7.4 mm

- lens: US6473249B1/example-4
- source: US6473249B1
- example: Example 4, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 7.45
- f_number: 2.8
- half_field_deg: 23.6
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block of plastic with five curved faces: the light goes in through one, is
reflected by three inside and goes out through the last one. The faces are tilted and have no axis
of symmetry, only a plane. By Olympus, from the patent "Prism optical system and image pickup
apparatus using the same".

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

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.66.
- Fields, field angle in deg as (x, y): (0, 0), (0, 14.7), (0, -14.7), (19.28, 0), (19.28, 14.7),
  (19.28, -14.7).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.97 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 3.0399998 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -5.2164033 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 7.2740724 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -3.9868828 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -3.5558379 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0060756 | 0.02122 | 0.026091 | -0.021823 | -0.099664 |
| x^0 y^2 | -9.036700E-04 | 0.012388 | 0.012218 | -0.017703 | -0.1545 |
| x^2 y^1 | -0.01806 | -0.0069835 | -0.0013807 | 1.611500E-04 | 0.0072603 |
| x^0 y^3 | -0.0048841 | -0.0011502 | -3.261400E-04 | 3.272100E-04 | -0.004739 |
| x^4 y^0 | -8.569900E-04 | -6.022500E-05 | -5.787300E-06 | 3.392200E-06 | 1.508200E-04 |
| x^2 y^2 | 0.0014371 | 7.944500E-04 | 4.587000E-05 |  | -0.0063667 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0.02 | 0 | 0 | decenter first |
| 4 | 0 | 0.0010612 | 47.09 | 0 | 0 | decenter first |
| 6 | 0 | 5.6100211 | -0.1 | 0 | 0 | decenter first |
| 8 | 0 | 7.8472142 | -82.08 | 0 | 0 | decenter first |
| 10 | 0 | -2.7725918 | -34.93 | 0 | 0 | decenter first |
| 12 | 0 | 0.0040777 | 0.09 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length in x | rays close to the middle ray | 7.6 | mm | 0.13 | printed | text, data of the example |
| fy | focal length in y | rays close to the middle ray | 7.3 | mm | 0.28 | printed | text, data of the example |
| height_x | image height in x | (19.28, 0) | 2.45 | mm | 0.05 | printed | text, data of the example |
| height_y | image height in y, mean of the two sides | (0, 14.7) and (0, -14.7) | 1.84 | mm | 0.05 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays with the printed aperture were traced to the image for all fields. They meet within
  0.015 to 0.058 mm (rms diameter).
- The patent prints an F-number of 2.8, not the diameter of the stop. 2.66 mm is the mean focal
  length divided by 2.8.
- The rows of the table are numbered 2 to 7 in the patent. They are read as 1 to 6.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
