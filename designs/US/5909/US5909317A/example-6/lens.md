# Head-mounted display eyepiece, 35 degrees wide

- lens: US5909317A/example-6
- source: US5909317A
- example: Example 6
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 21.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a video helmet by Olympus. One block of plastic or glass is lens and mirror at
once: the light of a small display goes in, is reflected twice inside and comes out to the eye.
The tilted faces have different shapes along and across. The patent is about distortion: opposite
points of the picture stay equally far from the middle.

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.3), (0, -13.3), (17.5, 0), (17.5, 13.3),
  (17.5, -13.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.509 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -101.708, x: -48.16 | 3.8135322 | 1.4922 / 57.5 | patent surface 2 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -58.072, x: -43.259 | -23.6112513 | mirror | patent surface 3 |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -101.708, x: -48.16 | 8.2830919 | mirror | patent surface 4 |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -131.765, x: -87.128 | 4.0387205 | air | patent surface 5 |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | patent surface 6, image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 2.618500E-06 | -3.748700E-12 | -2.920500E-13 | 4.988900E-19 | -0.39062 | -4.9087 | -0.21445 | -3.7357 |
| 5 | 0 | 0 | 2.353800E-08 | -1.665100E-10 | 4.216800E-22 | -1.607500E-15 | -2.2237 | 1.6221 | 347.86 | -0.41619 |
| 7 | 0 | 0 | 2.618500E-06 | -3.748700E-12 | -2.920500E-13 | 4.988900E-19 | -0.39062 | -4.9087 | -0.21445 | -3.7357 |
| 9 | 0 | 0 | -2.851800E-10 | 1.955000E-07 | 0 | 0 | 247.53 | -0.47698 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 27.508 | -11.78 | 0 | 0 | decenter first |
| 4 | 0 | -32.3519224 | 39.73 | 0 | 0 | decenter first |
| 6 | 0 | 22.4432333 | -39.73 | 0 | 0 | decenter first |
| 8 | 0 | -11.277549 | -45.08 | 0 | 0 | decenter first |
| 10 | 0 | 2.8064135 | 0.82 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height_17_5deg | distance of the middle ray from the middle of the display, along x | field (17.5, 0) | 7.11 | mm | 0.21 | printed | text: width of the display and field angle |
| incidence_angle_concave_mirror | angle between the middle ray and the normal of the concave mirror in front of the eye | field (0, 0) | 24.42 | deg | 0.1 | printed | text: phi_0 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The text says that the eye sees the picture at -1 dioptre, 1 m away. The table runs from the eye
  to the display, so the light runs towards a point 1 m behind the pupil plane.
- Traced: with a pupil of 4 mm the points on the display have rms diameters of 0.06 to 0.13 mm.
- Traced for a picture far away (0 dioptre) the points of this example are smaller than for the
  printed -1 dioptre.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
