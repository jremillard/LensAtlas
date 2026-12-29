# Camera lens made of one freeform prism, 5 mm

- lens: US5936773A/example-1
- source: US5936773A
- example: Example 1, in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 21.32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens that is a single small prism of 8 x 6 x 6 mm with three freeform faces, by Olympus,
for small electronic cameras. The second face works twice, once as a mirror by total reflection and
once as the exit. The stop and a flat low-pass filter lie in front of the prism.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j.
  The patent calls them C5 (y²), C7 (x²), C8 (y³), C10 (x²y), C12 (y⁴), C14 (x²y²), C16 (x⁴), C17
  (y⁵), C19 (x²y³), C21 (x⁴y).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y. Its
  thickness follows the new z axis.
- The patent gives the place of each surface (Y, Z) and its turn α from a reference plane. So each
  surface has a coordinate break to its place and one back. α has the opposite sign here; only so
  the light passes the middle of the stop and of the image.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 1.785.
- Fields, field angle in deg as (x, y): (0, 0), (21.32, 0), (0, 16.31), (0, -16.31), (21.32, 16.31),
  (21.32, -16.31).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.5 | 1.5163 / 64.2 | low-pass filter in front of the lens |
| 2 | sphere | infinity | 0.75 | air |  |
| 3 | sphere | infinity | 0.803 | air | stop, reference plane |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | 1.8061 / 40.9 | prism, entrance face |
| 6 | coordinate break |  | 2.748 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | mirror | prism, first mirror |
| 9 | coordinate break |  | -0.078 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | mirror | prism, second mirror |
| 12 | coordinate break |  | 0.078 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0 | air | prism, exit face, same face as the first mirror |
| 15 | coordinate break |  | 3.879 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0 | air | empty plane |
| 18 | sphere | infinity | 1 | 1.5163 / 64.1 | filter |
| 19 | sphere | infinity | 0.4 | 1.5163 / 64.1 | cover glass |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 8 | surface 11 | surface 14 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -3.6090E-02 | 1.7622E-02 | -4.0459E-02 | 1.7622E-02 |
| x^0 y^2 | 1.3831E-02 | 2.5299E-02 | -4.4848E-02 | 2.5299E-02 |
| x^2 y^1 | 1.5720E-03 | 2.4760E-04 | 4.0114E-04 | 2.4760E-04 |
| x^0 y^3 | -7.3679E-03 | -8.4559E-04 | 5.2867E-04 | -8.4559E-04 |
| x^4 y^0 | 0 | 0 | -1.0204E-04 | 0 |
| x^2 y^2 | 0 | 0 | -2.5073E-04 | 0 |
| x^0 y^4 | 0 | 0 | -1.0522E-04 | 0 |
| x^4 y^1 | 0 | 0 | 4.3005E-06 | 0 |
| x^2 y^3 | 0 | 0 | 2.1529E-05 | 0 |
| x^0 y^5 | 0 | 0 | 1.2722E-05 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -15.34 | 0 | 0 | decenter first |
| 6 | 0 | 0 | 15.34 | 0 | 0 | tilts first |
| 7 | 0 | 0.333 | 40.74 | 0 | 0 | decenter first |
| 9 | 0 | -0.333 | -40.74 | 0 | 0 | tilts first |
| 10 | 0 | 3.101 | -109.99 | 0 | 0 | decenter first |
| 12 | 0 | -3.101 | 109.99 | 0 | 0 | tilts first |
| 13 | 0 | 0.333 | 40.74 | 0 | 0 | decenter first |
| 15 | 0 | -0.333 | -40.74 | 0 | 0 | tilts first |
| 16 | 0 | -2.637 | 56.89 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_corner | height x of the middle ray on the image | field (21.32, 16.31) | 1.915 | mm | 0.04 | printed | text, half of the image size |
| y_corner | height y of the middle ray on the image | field (21.32, 16.31) | 1.465 | mm | 0.06 | printed | text, half of the image size |

## Printed but not compared

- The curves of the aberrations in the drawings.

## Notes

- The patent prints no focal length. The half field and the image size give about 5 mm.
- Surface 11 (FFS3): the patent prints one term as "C4"; between C12 and C16 it can only be C14.
- Check: a separate trace of this file with the full aperture. The light of every field meets within
  0.002 mm (middle) to 0.016 mm (worst edge or corner), root mean square.
