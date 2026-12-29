# Zoom lens with two folding freeform prisms, 24 to 50 mm equivalent

- lens: US6104537A/example-3
- source: US6104537A
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of the size 24 to 50 mm for a 35 mm camera, by Olympus, for small electronic cameras.
The front and the rear group are prisms with curved mirrors that fold the light. Ordinary lenses
between them move for the zoom.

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
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 37, plane.

| position | d15 | d20 | d22 | entrance pupil diameter | half field (deg) | half field y (deg) |
|---|---|---|---|---|---|---|
| 1 | 10.86362 | 0.1 | 2.23759 | 1.2 | 35.8 | 28.4 |
| 2 | 0.5 | 10.93214 | 1.76903 | 1.2 | 13.9 | 10.5 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.4 | air | reference plane, no glass |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | 84.94 | 0 | 1.5163 / 64.1 | front prism, entrance face |
| 4 | coordinate break |  | 4.36 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | front prism, first mirror |
| 7 | coordinate break |  | -4.36 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | 84.94 | 0 | mirror | front prism, second mirror, same face as the entrance face |
| 10 | coordinate break |  | 2.08 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | front prism, exit face |
| 13 | coordinate break |  | 2.77 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | d15 | air | stop |
| 16 | sphere | 18.4 | 1.74 | 1.6604 / 53.4 |  |
| 17 | sphere | -36.73 | 0.1 | air |  |
| 18 | sphere | 16.08 | 3.5 | 1.5517 / 64.5 |  |
| 19 | sphere | -10.36 | 1 | 1.7550 / 27.6 |  |
| 20 | sphere | -21.25 | d20 | air |  |
| 21 | sphere | 14.46 | 1 | 1.7550 / 27.6 |  |
| 22 | sphere | 6.43 | d22 | air |  |
| 23 | sphere | infinity | 0 | air | reference plane, no glass |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 0 | 1.5163 / 64.1 | rear prism, entrance face |
| 26 | coordinate break |  | 6.59 |  |  |
| 27 | coordinate break |  | 0 |  |  |
| 28 | even asphere | 45.8 | 0 | mirror | rear prism, first mirror |
| 29 | coordinate break |  | 0.57 |  |  |
| 30 | coordinate break |  | 0 |  |  |
| 31 | XY polynomial | infinity | 0 | mirror | rear prism, second mirror |
| 32 | coordinate break |  | -0.57 |  |  |
| 33 | coordinate break |  | 0 |  |  |
| 34 | even asphere | 45.8 | 0 | air | rear prism, exit face, same face as the first mirror |
| 35 | coordinate break |  | 3.66 |  |  |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 3 | 0 | 8.5913E-06 |
| 9 | 0 | 8.5913E-06 |
| 28 | 0 | -2.9042E-05 |
| 34 | 0 | -2.9042E-05 |

| term | surface 6 | surface 12 | surface 25 | surface 31 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 7.8561E-03 | 9.5005E-02 | 5.9561E-02 | 2.1658E-02 |
| x^0 y^2 | 8.7441E-03 | 1.2908E-01 | 7.2748E-02 | 2.3835E-02 |
| x^2 y^1 | 9.5149E-05 | 0 | 8.9294E-04 | -2.3545E-04 |
| x^0 y^3 | 3.8949E-04 | 0 | 1.9313E-03 | -3.4643E-04 |
| x^4 y^0 | 2.7282E-06 | 0 | 0 | 0 |
| x^2 y^2 | 3.7545E-05 | 0 | 0 | 0 |
| x^0 y^4 | 6.2120E-05 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -6.59 | 1.12 | 0 | 0 | decenter first |
| 4 | 0 | 6.59 | -1.12 | 0 | 0 | tilts first |
| 5 | 0 | -0.14 | -26.93 | 0 | 0 | decenter first |
| 7 | 0 | 0.14 | 26.93 | 0 | 0 | tilts first |
| 8 | 0 | -6.59 | 1.12 | 0 | 0 | decenter first |
| 10 | 0 | 6.59 | -1.12 | 0 | 0 | tilts first |
| 11 | 0 | -9.95 | 56.75 | 0 | 0 | decenter first |
| 13 | 0 | 9.95 | -56.75 | 0 | 0 | tilts first |
| 14 | 0 | -14.55 | 58.76 | 0 | 0 | decenter first |
| 24 | 0 | 0 | -6.5 | 0 | 0 | decenter first |
| 26 | 0 | 0 | 6.5 | 0 | 0 | tilts first |
| 27 | 0 | 0.22 | -49.2 | 0 | 0 | decenter first |
| 29 | 0 | -0.22 | 49.2 | 0 | 0 | tilts first |
| 30 | 0 | -5.02 | -76.49 | 0 | 0 | decenter first |
| 32 | 0 | 5.02 | 76.49 | 0 | 0 | tilts first |
| 33 | 0 | 0.22 | -49.2 | 0 | 0 | decenter first |
| 35 | 0 | -0.22 | 49.2 | 0 | 0 | tilts first |
| 36 | 0 | -0.17 | -58.76 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_edge_1 | height x of the middle ray on the image | position 1, field (35.8, 0) | 2.45 | mm | 0.049 | printed | text, image height |
| y_edge_1 | height y of the middle ray on the image | position 1, field (0, 28.4) | 1.84 | mm | 0.055 | printed | text, image height |
| x_edge_2 | height x of the middle ray on the image | position 2, field (13.9, 0) | 2.45 | mm | 0.049 | printed | text, image height |
| y_edge_2 | height y of the middle ray on the image | position 2, field (0, 10.5) | 1.84 | mm | 0.055 | printed | text, image height |

## Printed but not compared

- Px/Py, P2/P3 and the other ratios of powers.

## Notes

- The half fields x and y in the table are in degrees. The "image height" 2.45 x 1.84 mm of the text
  is the half size.
- The patent numbers the surface after the reference plane 14 a second time instead of 15.
- Surface 31: the row in the patent has no place and no index. The place (7) is printed below the
  table and used by no other surface, and the light is still inside the prism.
- The patent prints 84/94 for the radius of surface 9. It is the same face as surface 3, 84.94.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.004 mm (middle) to 0.034 mm (worst edge or corner) at position 1, and 0.003 mm (middle) to 0.007
  mm (worst edge or corner) at position 2, root mean square.
