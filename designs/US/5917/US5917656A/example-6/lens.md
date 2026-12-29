# Eyepiece for a head-worn display with a freeform prism, 38.91 mm

- lens: US5917656A/example-6
- source: US5917656A
- example: Example 6, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 38.91
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism with free curved faces folds the
light and works as the magnifier. The display stands to the side, so the faces have no plane of
symmetry. The table runs backwards, from the eye to the display. By Olympus, from the patent
"Decentered optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -500 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 8.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.36), (0, -11.36), (15, 0), (15, 11.36),
  (15, -11.36), (-15, 0), (-15, 11.36), (-15, -11.36).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 38.368 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 8.9148828 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -11.8106334 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 13.0239824 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -7.8343725 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -2.9975355 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0083676 | -0.0085725 | -0.0083676 | -0.0030804 | 0.0083775 |
| x^1 y^1 |  | -2.867700E-05 |  |  |  |
| x^0 y^2 | -5.496400E-04 | -0.0045097 | -5.496400E-04 | -3.642000E-04 | 0.0033939 |
| x^2 y^1 | -1.619600E-04 | -2.827100E-05 | -1.619600E-04 | -1.446000E-04 | 1.199500E-06 |
| x^1 y^2 |  | 9.347600E-08 |  |  |  |
| x^0 y^3 | -5.948600E-05 | -5.488100E-05 | -5.948600E-05 | -5.217000E-05 | -9.299600E-04 |
| x^4 y^0 | 2.606600E-06 | -1.491400E-08 | 2.606600E-06 | 3.316200E-06 | -2.387800E-06 |
| x^2 y^2 | -3.976200E-07 | 9.364200E-10 | -3.976200E-07 | 2.114500E-06 | 1.538100E-05 |
| x^0 y^4 | -1.667600E-07 | 1.385500E-06 | -1.667600E-07 | -2.320800E-06 | -5.862100E-05 |
| x^4 y^1 | 1.139100E-07 | -6.990600E-09 | 1.139100E-07 | 2.872300E-07 | 3.239000E-10 |
| x^2 y^3 | 3.091600E-08 | -1.826100E-08 | 3.091600E-08 | 1.525600E-07 | -3.212800E-08 |
| x^0 y^5 | -6.570000E-09 | -4.201200E-08 | -6.570000E-09 | -6.551000E-08 | -1.431100E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0.267 | 8.739 | 0.45 | 0.1 | 0 | decenter first |
| 4 | -0.2825598 | -8.669247 | 25.9304388 | -0.6199327 | 0.0437298 | decenter first |
| 6 | 0.1577571 | 3.8980599 | -25.9313685 | 0.5766422 | 0.2317636 | decenter first |
| 8 | 0.3342694 | 20.3749127 | -4.4200672 | -0.5497026 | -0.0077071 | decenter first |
| 10 | 0.2644778 | 8.8935862 | 46.8666585 | -2.172373 | -0.3287003 | decenter first |
| 12 | -0.07978 | -0.1792773 | -3.588286 | 0.6051373 | 1.2652489 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.024 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.036 to
  0.069 mm (rms diameter).
- Focal length: the patent prints none for this example. 38.91 mm was traced with a ray close to
  the axial ray (in y it is 39.71 mm).
- A face that is used more than once has a row for each pass.
- The distance of the object is negative, as printed: the user sees a virtual picture in front of
  the eye, so the light traced backwards from the eye runs together towards a point behind surface
  1.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
