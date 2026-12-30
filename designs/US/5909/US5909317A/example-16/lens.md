# Head-mounted display eyepiece, 17.7 degrees wide

- lens: US5909317A/example-16
- source: US5909317A
- example: Example 16
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 11.0
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a video helmet by Olympus. One block of plastic or glass is lens and mirror at
once: the light of a small display goes in, is reflected three times inside and comes out to the
eye. The tilted faces have different shapes along and across. The patent is about distortion:
opposite points of the picture stay equally far from the middle.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and a tilt, counted from the pupil. The
  shifts, tilts and distances here were calculated from these numbers.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 6.7), (0, -6.7), (8.85, 0), (8.85, 6.7),
  (8.85, -6.7).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35.13 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -96.055, x: -58.804 | -1.2859559 | 1.5254 / 56.25 | patent surface 2 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -49.966, x: -52.244 | -7.2994693 | mirror | patent surface 3 |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -96.055, x: -58.804 | 17.0249941 | mirror | patent surface 4 |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -198.343, x: -144.874 | -16.2471094 | mirror | patent surface 5 |
| 10 | coordinate break |  | 0 |  |  |
| 11 | anamorphic asphere | y: 56.215, x: -49.739 | -5.0970682 | air | patent surface 6 |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | patent surface 7, image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 8.327400E-07 | -1.254900E-10 | -9.899100E-13 | -1.752500E-17 | -0.85224 | -2.7723 | -0.4194 | 0.79585 |
| 5 | -0.0054 | -0.1183 | 6.984500E-07 | -2.726800E-12 | -3.403200E-14 | -4.907100E-21 | 0.10961 | -4.6485 | -0.23462 | 3.0671 |
| 7 | 0 | 0 | 8.327400E-07 | -1.254900E-10 | -9.899100E-13 | -1.752500E-17 | -0.85224 | -2.7723 | -0.4194 | 0.79585 |
| 9 | 4.4221 | 0.4297 | 3.187800E-07 | -2.314300E-12 | 4.078500E-12 | -1.292000E-18 | 0.046911 | 1.5938 | -1.0746 | -1.7627 |
| 11 | 3.7003 | 20 | -4.229600E-05 | 2.161000E-10 | -3.855400E-10 | 1.431900E-12 | 0.35603 | 0.62783 | -0.65895 | -0.58883 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 8.441 | -5.25 | 0 | 0 | decenter first |
| 4 | 0 | 12.6165946 | -40.96 | 0 | 0 | decenter first |
| 6 | 0 | -10.3706263 | 40.96 | 0 | 0 | decenter first |
| 8 | 0 | 23.9074791 | 0.61 | 0 | 0 | decenter first |
| 10 | 0 | -61.8564189 | -35.93 | 0 | 0 | decenter first |
| 12 | 0 | -3.0502235 | -1.43 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height_8_85deg | distance of the middle ray from the middle of the display, along x | field (8.85, 0) | 6.095 | mm | 0.18 | printed | text: width of the display and field angle |
| incidence_angle_concave_mirror | angle between the middle ray and the normal of the concave mirror in front of the eye | field (0, 0) | 20.18 | deg | 0.1 | printed | text: phi_0 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The text says that the eye sees the picture at -1 dioptre, 1 m away. The table runs from the eye
  to the display, so the light runs towards a point 1 m behind the pupil plane.
- Traced: with a pupil of 4 mm the points on the display have rms diameters of 0.11 to 0.13 mm.
- Traced for a picture far away (0 dioptre) the points of this example are smaller than for the
  printed -1 dioptre: 0.015 mm instead of 0.12 mm in the middle.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
