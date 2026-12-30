# Folded camera of two freeform prisms, 5 mm

- lens: US6327094B1/example-5
- source: US6327094B1
- example: Example 5, in text.md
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
| 1 | sphere | infinity | 0 | air | reference plane 1, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | first prism, entrance face |
| 4 | coordinate break |  | 1.25 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | first prism, first mirror |
| 7 | coordinate break |  | -1.25 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | first prism, second mirror, same face as the entrance |
| 10 | coordinate break |  | 3.04 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -12.77 | 0 | air | first prism, exit face |
| 13 | coordinate break |  | 1.16 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1.37 | air | stop, reference plane 2 |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | -7.26 | 0 | 1.4924 / 57.6 | second prism, entrance face |
| 18 | coordinate break |  | 2.32 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | second prism, first mirror |
| 21 | coordinate break |  | 1.3 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | second prism, second mirror |
| 24 | coordinate break |  | -1.3 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | air | second prism, exit face, same face as the first mirror |
| 27 | coordinate break |  | 3.31 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 3.92 | 1.5163 / 64.1 | low-pass filter |
| 30 | sphere | infinity | 1.6 | air | low-pass filter |
| 31 | sphere | infinity | 0.75 | 1.4875 / 70.2 | cover glass |
| 32 | sphere | infinity | 1.21 | air | cover glass |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 20 | surface 23 | surface 26 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 1.7703E-02 | 2.4784E-02 | 1.7703E-02 | 2.1357E-02 | 3.7819E-02 | 2.1357E-02 |
| x^0 y^2 | 1.2541E-02 | 3.0103E-02 | 1.2541E-02 | 5.1898E-03 | 2.6303E-02 | 5.1898E-03 |
| x^2 y^1 | -2.2282E-04 | -7.1594E-04 | -2.2282E-04 | 8.3640E-04 | -5.3115E-05 | 8.3640E-04 |
| x^0 y^3 | -3.4808E-04 | -1.5659E-03 | -3.4808E-04 | -1.1399E-04 | -4.9381E-04 | -1.1399E-04 |
| x^4 y^0 | 3.4612E-05 | 1.1480E-04 | 3.4612E-05 | 2.1316E-06 | 7.9618E-05 | 2.1316E-06 |
| x^2 y^2 | -1.3636E-04 | -1.2581E-04 | -1.3636E-04 | -3.9460E-04 | -1.2365E-04 | -3.9460E-04 |
| x^0 y^4 | 3.7812E-05 | 3.4035E-04 | 3.7812E-05 | 1.9177E-05 | 4.3659E-05 | 1.9177E-05 |
| x^4 y^1 | 6.7884E-06 | 1.8205E-05 | 6.7884E-06 | -3.7670E-05 | -1.5126E-05 | -3.7670E-05 |
| x^2 y^3 | -2.4525E-05 | -5.6904E-05 | -2.4525E-05 | -3.6694E-05 | -8.1824E-07 | -3.6694E-05 |
| x^0 y^5 | -1.3942E-06 | -3.1366E-05 | -1.3942E-06 | 2.6250E-06 | -6.0095E-06 | 2.6250E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 4.65 | 22.96 | 0 | 0 | decenter first |
| 4 | 0 | -4.65 | -22.96 | 0 | 0 | tilts first |
| 5 | 0 | -0.22 | 40.03 | 0 | 0 | decenter first |
| 7 | 0 | 0.22 | -40.03 | 0 | 0 | tilts first |
| 8 | 0 | 4.65 | 22.96 | 0 | 0 | decenter first |
| 10 | 0 | -4.65 | -22.96 | 0 | 0 | tilts first |
| 11 | 0 | 6.38 | -33.06 | 0 | 0 | decenter first |
| 13 | 0 | -6.38 | 33.06 | 0 | 0 | tilts first |
| 14 | 0 | 7 | -28.03 | 0 | 0 | decenter first |
| 16 | 0 | 0 | -11.28 | 0 | 0 | decenter first |
| 18 | 0 | 0 | 11.28 | 0 | 0 | tilts first |
| 19 | 0 | 0.15 | -56.3 | 0 | 0 | decenter first |
| 21 | 0 | -0.15 | 56.3 | 0 | 0 | tilts first |
| 22 | 0 | -3.66 | -84.8 | 0 | 0 | decenter first |
| 24 | 0 | 3.66 | 84.8 | 0 | 0 | tilts first |
| 25 | 0 | 0.15 | -56.3 | 0 | 0 | decenter first |
| 27 | 0 | -0.15 | 56.3 | 0 | 0 | tilts first |
| 28 | 0 | 0 | -61.97 | 0 | 0 | decenter first |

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
- Surfaces 6 and 9: the patent prints FFS1 and FFS2 the wrong way round. Its text says that the
  first and the third face are the same.
- Surfaces 20 and 26 (FFS3): the second term is printed as C8; it is C6. C13 and C19 are printed as
  "x 10^4" and "x 10^5"; the minus signs are missing.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.002 mm (middle) to 0.012 mm (worst edge or corner), root mean square.
