# Folded camera lens in one block, one mirror used twice, 24 x 32 degrees

- lens: US6120156A/embodiment-1
- source: US6120156A
- example: numerical value embodiment 1
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 19.8
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block. The light goes in through a front face, meets two curved mirrors three
times (the first one twice), and goes out through a last face. The mirrors have no axis of
symmetry, only a plane. By Canon, from the patent "Optical element and optical system having the
same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first one,
  with Z along the light that comes in. It counts tilts counterclockwise, with z to the right and
  y up. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, diameter 3.
- Fields, field angle in deg as (x, y): (0, 0), (0, 12.2), (0, -12.2), (16.1, 0), (16.1, 12.2),
  (16.1, -12.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | air | stop, surface 1 in the patent |
| 2 | sphere | -9.327 | 9.5 | 1.49171 / 57.4 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -6.3436189 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 6.7595919 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -4.5509328 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | -18.275 | -4.0062069 | air | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.0130773 | 0.00296748 | -0.0130773 |
| x^0 y^2 | -0.00675929 | 0.00790687 | -0.00675929 |
| x^2 y^1 | 4.114680E-04 | 7.370200E-04 | 4.114680E-04 |
| x^0 y^3 | 1.825960E-04 | 5.085480E-04 | 1.825960E-04 |
| x^4 y^0 | 1.416460E-05 | 1.133500E-05 | 1.416460E-05 |
| x^2 y^2 | -1.653320E-05 | -5.575520E-05 | -1.653320E-05 |
| x^0 y^4 | -2.558210E-06 | -3.401010E-05 | -2.558210E-06 |
| x^4 y^1 | -1.121650E-06 | -6.391600E-07 | -1.121650E-06 |
| x^2 y^3 | 5.556540E-11 | 3.459650E-06 | 5.556540E-11 |
| x^0 y^5 | -8.682650E-08 | 1.846730E-06 | -8.682650E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 5 | 0 | -2.9560276 | -40 | 0 | 0 | decenter first |
| 7 | 0 | -1.8131512 | 40 | 0 | 0 | decenter first |
| 9 | 0 | 10.5188408 | 47.88 | 0 | 0 | decenter first |
| 11 | 0 | 0.0025803 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 12.2) and (0, -12.2) | 2.3 | mm | 0.11 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (16.1, 0) | 3.1 | mm | 0.32 | printed | head of the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The traced picture measures 4.49 mm along y and 6.69 mm along x, the printed size is 4.6 and 6.2
  mm.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.015 to 0.025 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
