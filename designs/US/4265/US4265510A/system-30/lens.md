# Telescope, mirrors, 3 elements, 100 mm, f/3.0

- lens: US4265510A/system-30
- source: US4265510A
- example: system 30 of the patent
- type: telescope, mirrors
- elements: 3
- surfaces: conic, mirror, tilted and decentered
- materials: mirror
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.0
- half_field_deg: 5.706
- wavelength_um: 10
- reading: AI

## Description

An off-axis telescope with three conic mirrors that are tilted and decentered, without obscuration,
from the patent "Three mirror anastigmatic optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 32.4.
- Fields, field angle in deg as (x, y): (0, -2.5), (0, -2.25), (0, -2.75), (5, -2.5), (5, -2.25),
  (5, -2.75).
- Wavelengths: 10 um. The patent gives none, and the mirrors do not depend on it.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 80.19 | air | stop |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -112.58 | 0 | mirror | conic |
| 4 | coordinate break |  | 0 |  |  |
| 5 | coordinate break |  | -49.222 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -33.574 | 0 | mirror | conic |
| 8 | coordinate break |  | 0 |  |  |
| 9 | coordinate break |  | 58.603 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -46.402 | 0 | mirror | conic |
| 12 | coordinate break |  | 0 |  |  |
| 13 | coordinate break |  | -46.703 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 0 | air |  |
| 16 | coordinate break |  | 0 |  | to the image |
| 17 | coordinate break |  |  |  | image |

| surface | K |
|---|---|
| 3 | -0.7762 |
| 7 | -3.4876 |
| 11 | -0.18303 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 31.6 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 5 | 0 | -31.6 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 32.297 | -2.2521 | 0 | 0 | decenter first |
| 8 | 0 | 0 | 2.2521 | 0 | 0 | decenter first |
| 9 | 0 | -32.297 | 0 | 0 | 0 | decenter first |
| 10 | 0 | 33.537 | -2.0983 | 0 | 0 | decenter first |
| 12 | 0 | 0 | 2.0983 | 0 | 0 | decenter first |
| 13 | 0 | -33.537 | 0 | 0 | 0 | decenter first |
| 14 | 0 | 31.6 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 17 | 0 | -31.6 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | image shift in x of the chief ray of the field (0, -2.5) over the change of the tangent of the x field angle, for small angles | 100 | mm | 0.51 | printed | system data |
| d80 | diameter with 80% of the rays, largest over the field, divided by the focal length |  | 100 | urad | 50 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The patent has a focal length of 1. All lengths here are 100 times larger.
- The patent says "50 to 100 microradian" quality without defining it, so the spot size is a weak
  test.
- The patent does not define the focal length of the tilted system. With this definition it is 100.0;
  the three mirrors without tilts and decenters would have 97.3.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- The patent prints an F-number of 3.0. The printed focal length over the pupil diameter is 3.09.
- A second AI compared the numbers with the source and corrected: F-number.
