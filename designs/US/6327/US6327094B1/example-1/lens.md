# Folded camera of two freeform prisms, 5 mm

- lens: US6327094B1/example-1
- source: US6327094B1
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K = 0 is a sphere.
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
| 1 | sphere | infinity | -1.67 | air | reference plane 1, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | 1.4924 / 57.6 | first prism, entrance face |
| 4 | coordinate break |  | 6.62 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | first prism, first mirror |
| 7 | coordinate break |  | -6.62 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | first prism, second mirror, same face as the entrance |
| 10 | coordinate break |  | 2.75 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | even asphere | -16.57 | 0 | air | first prism, exit face |
| 13 | coordinate break |  | 1.49 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 1.02 | air | stop, reference plane 2 |
| 16 | coordinate break |  | 0 |  |  |
| 17 | even asphere | -26.91 | 0 | 1.4924 / 57.6 | second prism, entrance face |
| 18 | coordinate break |  | 2.82 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 0 | mirror | second prism, first mirror |
| 21 | coordinate break |  | 1.55 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 0 | mirror | second prism, second mirror |
| 24 | coordinate break |  | -1.55 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 0 | air | second prism, exit face, same face as the first mirror |
| 27 | coordinate break |  | 3.76 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 3.92 | 1.5163 / 64.1 | low-pass filter |
| 30 | sphere | infinity | 1.6 | air | low-pass filter |
| 31 | sphere | infinity | 0.75 | 1.4875 / 70.2 | cover glass |
| 32 | sphere | infinity | 1.21 | air | cover glass |
| 33 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 4.7848E-04 | -1.2546E-05 | 8.7139E-07 | -3.1595E-08 |
| 17 | 0 | 1.8212E-04 | 2.1260E-04 | -6.0489E-05 | 8.6951E-06 |

| term | surface 3 | surface 6 | surface 9 | surface 20 | surface 23 | surface 26 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 1.2969E-02 | 1.9940E-02 | 1.2969E-02 | 2.8632E-02 | 3.5073E-02 | 2.8632E-02 |
| x^0 y^2 | 7.4440E-03 | 2.0506E-02 | 7.4440E-03 | 9.9752E-03 | 2.7484E-02 | 9.9752E-03 |
| x^2 y^1 | -2.8015E-04 | -3.5141E-04 | -2.8015E-04 | -8.5106E-04 | 1.5358E-04 | -8.5106E-04 |
| x^0 y^3 | -5.3403E-05 | 6.4395E-06 | -5.3403E-05 | 1.6730E-04 | 4.3563E-04 | 1.6730E-04 |
| x^4 y^0 | -2.4805E-05 | -7.9063E-05 | -2.4805E-05 | -5.1246E-06 | 4.4102E-05 | -5.1246E-06 |
| x^2 y^2 | 7.1755E-06 | -3.5554E-05 | 7.1755E-06 | -1.3585E-04 | -5.4020E-06 | -1.3585E-04 |
| x^0 y^4 | 1.6393E-05 | 1.2976E-04 | 1.6393E-05 | 5.7836E-05 | 8.0934E-05 | 5.7836E-05 |
| x^4 y^1 | 1.2560E-05 | 1.6268E-05 | 1.2560E-05 | 2.4460E-05 | 6.8142E-06 | 2.4460E-05 |
| x^2 y^3 | -2.2063E-06 | -1.1310E-05 | -2.2063E-06 | 1.1167E-05 | 4.6422E-06 | 1.1167E-05 |
| x^0 y^5 | 2.8097E-07 | 1.9381E-06 | 2.8097E-07 | -5.9178E-06 | 5.4809E-06 | -5.9178E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.18 | -16 | 0 | 0 | decenter first |
| 4 | 0 | -5.18 | 16 | 0 | 0 | tilts first |
| 5 | 0 | 0.62 | 13.62 | 0 | 0 | decenter first |
| 7 | 0 | -0.62 | -13.62 | 0 | 0 | tilts first |
| 8 | 0 | 5.18 | -16 | 0 | 0 | decenter first |
| 10 | 0 | -5.18 | 16 | 0 | 0 | tilts first |
| 11 | 0 | 11.3 | -72.61 | 0 | 0 | decenter first |
| 13 | 0 | -11.3 | 72.61 | 0 | 0 | tilts first |
| 14 | 0 | 14.45 | -63.36 | 0 | 0 | decenter first |
| 16 | 0 | 0.4 | -0.75 | 0 | 0 | decenter first |
| 18 | 0 | -0.4 | 0.75 | 0 | 0 | tilts first |
| 19 | 0 | 0 | 53.99 | 0 | 0 | decenter first |
| 21 | 0 | 0 | -53.99 | 0 | 0 | tilts first |
| 22 | 0 | 4.78 | 84.91 | 0 | 0 | decenter first |
| 24 | 0 | -4.78 | -84.91 | 0 | 0 | tilts first |
| 25 | 0 | 0 | 53.99 | 0 | 0 | decenter first |
| 27 | 0 | 0 | -53.99 | 0 | 0 | tilts first |
| 28 | 0 | 0.54 | 63.36 | 0 | 0 | decenter first |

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
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.002 mm (middle) to 0.006 mm (worst edge or corner), root mean square.
