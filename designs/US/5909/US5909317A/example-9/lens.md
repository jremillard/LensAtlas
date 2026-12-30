# Head-mounted display eyepiece, 43 degrees wide

- lens: US5909317A/example-9
- source: US5909317A
- example: Example 9
- type: headset eyepiece
- elements: 1
- surfaces: sphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 26.2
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.5), (0, -16.5), (21.5, 0), (21.5, 16.5),
  (21.5, -16.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.432 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | anamorphic asphere | y: -88.296, x: -63.769 | 9.5495076 | 1.4922 / 57.5 | patent surface 2 |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: -67.943, x: -53.285 | -25.166934 | mirror | patent surface 3 |
| 6 | coordinate break |  | 0 |  |  |
| 7 | anamorphic asphere | y: -88.296, x: -63.769 | 5.3381377 | mirror | patent surface 4 |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: -32.889, x: -33.803 | 4.8494379 | air | patent surface 5 |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | patent surface 6, image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 2.047100E-06 | 1.636500E-15 | -4.749700E-14 | -4.872300E-16 | -0.32624 | 53.482 | 0.23057 | -0.69041 |
| 5 | 0 | 0 | 1.326800E-09 | -1.014900E-11 | 1.612800E-19 | -1.219100E-15 | -22.87 | -3.5198 | 13.749 | 0.14258 |
| 7 | 0 | 0 | 2.047100E-06 | 1.636500E-15 | -4.749700E-14 | -4.872300E-16 | -0.32624 | 53.482 | 0.23057 | -0.69041 |
| 9 | 0 | 0 | 8.381200E-05 | -1.303900E-07 | 0 | 0 | 0.033959 | 0.14213 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 36.547 | -17.95 | 0 | 0 | decenter first |
| 4 | 0 | -32.1730291 | 32.05 | 0 | 0 | decenter first |
| 6 | 0 | 22.2018542 | -32.05 | 0 | 0 | decenter first |
| 8 | 0 | -15.1716099 | -42.33 | 0 | 0 | decenter first |
| 10 | 0 | -3.3091203 | 12.74 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height_21_5deg | distance of the middle ray from the middle of the display, along x | field (21.5, 0) | 10.16 | mm | 0.3 | printed | text: width of the display and field angle |
| incidence_angle_concave_mirror | angle between the middle ray and the normal of the concave mirror in front of the eye | field (0, 0) | 22.99 | deg | 0.1 | printed | text: phi_0 |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The text says that the eye sees the picture at -1 dioptre, 1 m away. The table runs from the eye
  to the display, so the light runs towards a point 1 m behind the pupil plane.
- Traced: with a pupil of 4 mm the points on the display have rms diameters of 0.02 to 0.12 mm.
- Traced for a picture far away (0 dioptre) the points of this example are smaller than for the
  printed -1 dioptre.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
