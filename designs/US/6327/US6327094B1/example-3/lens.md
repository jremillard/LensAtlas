# Folded camera of two freeform prisms, 5 mm

- lens: US6327094B1/example-3
- source: US6327094B1
- example: Example 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very flat camera lens for electronic cameras and endoscopes, by Olympus. It has no ordinary lens:
two plastic prisms with curved, freeform faces fold the light and form the picture. Some faces work
twice, once as a window and once as a mirror by total reflection. The stop lies between the prisms.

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
- The patent gives the place of each surface (Y, Z) and its turn α from a reference plane. So each
  surface has a coordinate break to its place and one back. α has the opposite sign here; only so
  the light passes the middle of the stop and of the image.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter 1.78.
- Fields, field angle in deg as (x, y): (0, 0), (26.1, 0), (0, 20.2), (0, -20.2), (26.1, 20.2),
  (26.1, -20.2).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 33, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.36 | air | reference plane 1, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -17.97 | 0 | 1.4924 / 57.6 | first prism, entrance face |
| 4 | coordinate break |  | 4.65 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | first prism, first mirror |
| 7 | coordinate break |  | 1.52 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | first prism, second mirror |
| 10 | coordinate break |  | -1.52 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | first prism, exit face, same face as the first mirror |
| 13 | coordinate break |  | 5.26 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 2.77 | air | stop, reference plane 2 |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | second prism, entrance face |
| 18 | coordinate break |  | 1.57 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | second prism, first mirror |
| 21 | coordinate break |  | -1.57 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | second prism, second mirror, same face as the entrance |
| 24 | coordinate break |  | 2.78 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | sphere | -7.38 | 0 | air | second prism, exit face |
| 27 | coordinate break |  | 0.77 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 3.92 | 1.5163 / 64.1 | low-pass filter |
| 30 | sphere | infinity | 1.6 | air | low-pass filter |
| 31 | sphere | infinity | 0.75 | 1.4875 / 70.2 | cover glass |
| 32 | sphere | infinity | 1.21 | air | cover glass |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 6 | surface 9 | surface 12 | surface 17 | surface 20 | surface 23 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 4.6619E-03 | -5.9402E-03 | 4.6619E-03 | -2.2750E-02 | -3.3449E-02 | -2.2750E-02 |
| x^0 y^2 | 1.0103E-02 | 7.9395E-03 | 1.0103E-02 | -6.4484E-03 | -1.8715E-02 | -6.4484E-03 |
| x^2 y^1 | 5.3309E-04 | -2.2567E-03 | 5.3309E-04 | -3.5583E-04 | 2.0166E-03 | -3.5583E-04 |
| x^0 y^3 | 2.5809E-04 | 4.2495E-04 | 2.5809E-04 | -3.9258E-04 | -3.0297E-04 | -3.9258E-04 |
| x^4 y^0 | 3.9107E-04 | 3.8769E-04 | 3.9107E-04 | 6.1743E-04 | 2.9735E-04 | 6.1743E-04 |
| x^2 y^2 | -7.9465E-04 | -1.3643E-03 | -7.9465E-04 | -8.6592E-04 | -7.9739E-04 | -8.6592E-04 |
| x^0 y^4 | -2.5990E-05 | -4.9097E-06 | -2.5990E-05 | -4.4177E-05 | 2.5504E-05 | -4.4177E-05 |
| x^4 y^1 | -7.7132E-05 | -1.4836E-04 | -7.7132E-05 | 1.8522E-04 | 1.0997E-04 | 1.8522E-04 |
| x^2 y^3 | -1.1982E-04 | -4.1700E-04 | -1.1982E-04 | 1.7964E-04 | 2.3093E-04 | 1.7964E-04 |
| x^0 y^5 | -2.4626E-06 | -5.1395E-06 | -2.4626E-06 | -4.2969E-06 | -1.2170E-05 | -4.2969E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -2.38 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 2.38 | 0 | 0 | tilts first |
| 5 | 0 | 0.06 | 52.83 | 0 | 0 | decenter first |
| 7 | 0 | -0.06 | -52.83 | 0 | 0 | tilts first |
| 8 | 0 | 5.2 | 77.26 | 0 | 0 | decenter first |
| 10 | 0 | -5.2 | -77.26 | 0 | 0 | tilts first |
| 11 | 0 | 0.06 | 52.83 | 0 | 0 | decenter first |
| 13 | 0 | -0.06 | -52.83 | 0 | 0 | tilts first |
| 14 | 0 | 1.3 | 43.02 | 0 | 0 | decenter first |
| 16 | 0 | 3.46 | 14.25 | 0 | 0 | decenter first |
| 18 | 0 | -3.46 | -14.25 | 0 | 0 | tilts first |
| 19 | 0 | -0.24 | 36.21 | 0 | 0 | decenter first |
| 21 | 0 | 0.24 | -36.21 | 0 | 0 | tilts first |
| 22 | 0 | 3.46 | 14.25 | 0 | 0 | decenter first |
| 24 | 0 | -3.46 | -14.25 | 0 | 0 | tilts first |
| 25 | 0 | 5.68 | -34.74 | 0 | 0 | decenter first |
| 27 | 0 | -5.68 | 34.74 | 0 | 0 | tilts first |
| 28 | 0 | 6.33 | -40.32 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge | height x of the middle ray on the image | field (26.1, 0) | 2.45 | mm | 0.049 | printed | text, size of the image sensor (half) |
| y_edge | height y of the middle ray on the image | field (0, 20.2) | 1.84 | mm | 0.037 | printed | text, size of the image sensor (half) |

## Printed but not compared

- The curves of the aberrations in the drawings.

## Notes

- The patent prints no exact focal length. It says that the lens corresponds to 5 mm.
- "Image pickup device size" in the text is the half size: a field of 26.1 degrees and 5 mm give
  2.45 mm.
- Surface 17: the patent prints one term as "C1I"; read as C11.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.026 mm (middle) to 0.150 mm (worst edge or corner), root mean square.
