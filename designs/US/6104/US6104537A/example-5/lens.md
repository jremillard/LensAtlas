# Zoom lens with two folding freeform prisms, 50 to 150 mm equivalent

- lens: US6104537A/example-5
- source: US6104537A
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of the size 50 to 150 mm for a 35 mm camera, by Olympus, for small electronic cameras.
The front and the rear group are prisms with curved mirrors that fold the light. Ordinary lenses
between them move for the zoom.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j.
  In the patent they are called C4 (x²), C6 (y²), C8 (x²y), C10 (y³), C11 (x⁴), C13 (x²y²), C15
  (y⁴), C17 (x⁴y), C19 (x²y³), C21 (y⁵).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y. Its
  thickness follows the new z axis.
- The mirrors are turned by the angle θ of the patent against the middle ray. A coordinate break of
  the same angle before and after each mirror makes the axis follow the middle ray.

## System

- Object at infinity.
- Stop: surface 11.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 27, plane.

| position | d8 | d10 | d11 | d13 | entrance pupil diameter | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 0.5 | 7.24647 | 10.03889 | 2.44285 | 2.3 | 21 | 16.1 |
| 2 | 7.24647 | 0.5 | 6.48301 | 5.99874 | not given | not given | not given |
| 3 | 7.24647 | 0.5 | 0.61055 | 11.8712 | 4.8 | 7.3 | 5.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 20 | 1.5163 / 64.10 | front prism, entrance face |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | mirror | front prism, first mirror |
| 4 | coordinate break |  | -18 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | front prism, second mirror |
| 7 | coordinate break |  | 22 |  |  |
| 8 | XY polynomial | infinity | d8 | air | front prism, exit face |
| 9 | sphere | -14.449 | 0.84 | 1.5163 / 64.10 |  |
| 10 | sphere | 19.261 | d10 | air |  |
| 11 | sphere | infinity | d11 | air | stop |
| 12 | sphere | 19.501 | 3.653 | 1.5163 / 64.10 |  |
| 13 | sphere | -15.219 | d13 | air |  |
| 14 | XY polynomial | infinity | 12 | 1.5163 / 64.10 | rear prism, entrance face |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 0 | mirror | rear prism, first mirror |
| 17 | coordinate break |  | -10 |  |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 0 | mirror | rear prism, second mirror |
| 20 | coordinate break |  | 15 |  |  |
| 21 | XY polynomial | infinity | 1 | air | rear prism, exit face |
| 22 | sphere | infinity | 1.2 | 1.5477 / 62.90 | filter |
| 23 | sphere | infinity | 1 | 1.5163 / 64.10 | filter |
| 24 | sphere | infinity | 1 | air |  |
| 25 | sphere | infinity | 1 | 1.5163 / 64.10 | cover glass |
| 26 | sphere | infinity | 1.111 | air |  |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 6 | surface 8 | surface 14 | surface 16 | surface 19 | surface 21 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -7.5009E-03 | -4.5987E-04 | 6.0726E-04 | -2.3484E-02 | -4.8581E-02 | -5.0296E-03 | 6.0440E-03 | -6.4286E-02 |
| x^0 y^2 | -2.1698E-02 | -1.9408E-03 | 8.7402E-04 | -2.1221E-02 | -5.3709E-02 | -3.3812E-03 | 8.5386E-03 | -7.1481E-03 |
| x^2 y^1 | 7.8091E-05 | 1.3215E-04 | 2.0211E-04 | 5.3902E-04 | -1.2825E-03 | -3.6898E-04 | -2.4966E-04 | -7.8478E-04 |
| x^0 y^3 | 0 | 3.3112E-06 | -2.6217E-07 | 0 | 0 | -8.2047E-05 | -1.3052E-05 | 0 |
| x^4 y^0 | 9.6725E-06 | 4.5966E-06 | -2.3841E-06 | -2.2316E-05 | -2.3811E-04 | -2.5859E-06 | 5.7932E-06 | 6.3197E-04 |
| x^2 y^2 | 8.1066E-06 | 2.0848E-06 | -9.6467E-06 | -6.5861E-05 | -4.7220E-04 | 4.3038E-06 | 9.7100E-06 | 4.4927E-04 |
| x^0 y^4 | 3.0824E-05 | 5.0426E-06 | -5.4325E-08 | -2.4822E-05 | -8.0028E-05 | 1.5714E-05 | 1.1470E-05 | 7.0314E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 15 | 0 | 0 | -22.5 | 0 | 0 | decenter first |
| 17 | 0 | 0 | -22.5 | 0 | 0 | decenter first |
| 18 | 0 | 0 | -22.5 | 0 | 0 | decenter first |
| 20 | 0 | 0 | -22.5 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge_1 | height x of the middle ray on the image | position 1, field (21, 0) | 2.45 | mm | 0.049 | printed | text, image height |
| y_edge_1 | height y of the middle ray on the image | position 1, field (0, 16.1) | 1.84 | mm | 0.055 | printed | text, image height |

## Printed but not compared

- Px/Py, P2/P3 and the other ratios of powers.

## Notes

- The half fields x and y in the table are in degrees. The "image height" 2.45 x 1.84 mm of the text
  is the half size.
- Position 2: the patent gives the spaces, but no field and no pupil. It is as sharp in the middle
  as the other two.
- The patent gives the turn θ of each mirror against the incoming middle ray. The other sign gives a
  blurred picture.
- Position 3: with the printed field of 7.3 x 5.5 degrees the picture is only 2.31 x 1.67 mm, not
  2.45 x 1.84. The focus is right, so the reason is not known. No expected value for it.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.004 mm (middle) to 0.018 mm (worst edge or corner) at position 1, and 0.001 mm (middle) to 0.019
  mm (worst edge or corner) at position 3, root mean square.
