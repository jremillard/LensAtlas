# Off-axis camera, mirrors, 3 elements, 90 mm, f/2.73

- lens: US9703084B2/embodiment-1
- source: US9703084B2
- example: embodiment 1 of the patent
- type: off-axis camera, mirrors
- elements: 3
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirror
- configurations: 1
- object: infinity
- focal_length_mm: 90
- f_number: 2.73
- half_field_deg: 18.28
- wavelength_um: 10
- reading: AI

## Description

An off-axis imaging system with three mirrors, of which at least two are XY polynomials, by Tsinghua
University, from the patent "Off-axial three-mirror optical system with freeform surfaces".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 33.
- Fields, field angle in deg as (x, y): (0, -14), (0, -10), (0, -18), (3.2, -14), (3.2, -10), (3.2,
  -18).
- Wavelengths: 10 um. The main one is 10 um.
- Image: surface 8, plane, tilted. Its center is 180.163 below the axis.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | 183.213171 | -127.722 | mirror |  |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 0 | mirror | stop |
| 4 | coordinate break |  | 0 |  |  |
| 5 | coordinate break |  | 121.183 |  |  |
| 6 | XY polynomial | -290.0501444 | -206.455 | mirror |  |
| 7 | coordinate break |  | 0 |  | to the image |
| 8 | sphere | infinity |  |  | detector, image |

| term | surface 1 | surface 6 |
|---|---|---|
| K | -0.0293511225 | -2.872462318 |
| x^0 y^1 | -6.4880997149E-01 | -3.6959918412E-01 |
| x^2 y^0 | -8.4098683492E-04 | -8.2111490156E-05 |
| x^0 y^2 | -1.333329356E-03 | -1.1026138669E-04 |
| x^2 y^1 | 9.2509319707E-06 | -2.1257440194E-06 |
| x^0 y^3 | 8.1672537673E-07 | -2.1580606917E-06 |
| x^4 y^0 | -1.6110371752E-08 | -1.581962015E-08 |
| x^2 y^2 | -1.459829389E-07 | -3.4614018946E-08 |
| x^0 y^4 | -1.3753088937E-08 | -1.8856063917E-08 |
| x^4 y^1 | 5.411761351E-10 | -2.4395788322E-11 |
| x^2 y^3 | 6.3061780739E-10 | -5.2376958965E-11 |
| x^0 y^5 | -2.3734235891E-11 | -2.8843154276E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -24.78 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 24.78 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 0 | 0 | 0 | decenter first |
| 7 | 0 | -180.163 | -18.32 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | image shift in x of the chief ray of the central field over the change of the tangent of the x field angle, for small angles | 90 | mm | 1 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The patent only says "about 90 mm".
- The patent does not say how the focal length of this off-axis system is defined. The definition here
  is a choice, and other ones differ by several percent.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- The patent does not define the sense of its "counterclockwise" angles. With the signs given here the rms
  spot size on the detector is 3 to 7 um for all six fields, well below the diffraction limit, as the patent
  says. The other sign of the detector tilt gives more than 1 mm.
- A second AI compared the numbers with the source and corrected: the image is the tilted detector (surface
  8), not an untilted plane behind two more coordinate breaks.
