# Eyepiece for a head-worn display with a freeform prism, 24.32 mm

- lens: US6097354A/example-4
- source: US6097354A
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 24.32
- half_field_deg: 21.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism with only two free curved faces: the
light goes in through the front face, is reflected by the rear face, and leaves through the front
face again. The table runs backwards, from the eye to the display. By Olympus, from the patent
"Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.3), (0, -13.3), (17.5, 0), (17.5, 13.3),
  (17.5, -13.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 31.54 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -18.3170424 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -18.1015771 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 7.0208937 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.017294 | -0.0029474 | -0.017294 |
| x^0 y^2 | -0.0066362 | -0.003247 | -0.0066362 |
| x^2 y^1 | 3.438900E-04 | 2.287800E-04 | 3.438900E-04 |
| x^0 y^3 | -0.0013829 | 1.774100E-04 | -0.0013829 |
| x^4 y^0 | -1.912900E-05 | 6.382900E-06 | -1.912900E-05 |
| x^2 y^2 | -2.165300E-04 | 1.445000E-05 | -2.165300E-04 |
| x^0 y^4 | -3.596900E-05 | 2.251100E-05 | -3.596900E-05 |
| x^4 y^1 | -1.187200E-06 | 2.335900E-07 | -1.187200E-06 |
| x^2 y^3 | 9.900100E-06 | 3.961100E-08 | 9.900100E-06 |
| x^0 y^5 | 6.876700E-06 | 2.135300E-06 | 6.876700E-06 |
| x^6 y^0 | 1.363100E-07 | -2.005900E-08 | 1.363100E-07 |
| x^4 y^2 | 8.005200E-07 | -5.889600E-08 | 8.005200E-07 |
| x^2 y^4 | 6.201400E-07 | -3.970000E-08 | 6.201400E-07 |
| x^0 y^6 | -2.153800E-07 | 1.222100E-07 | -2.153800E-07 |
| x^6 y^1 | -1.585800E-08 | -4.514400E-09 | -1.585800E-08 |
| x^4 y^3 | -4.121600E-08 | -6.880100E-09 | -4.121600E-08 |
| x^2 y^5 | -3.438600E-08 | -6.070300E-09 | -3.438600E-08 |
| x^0 y^7 | 1.405700E-09 | 2.394300E-09 | 1.405700E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 12.395 | -137.87 | 0 | 0 | decenter first |
| 4 | 0 | -1.4365045 | 165.65 | 0 | 0 | decenter first |
| 6 | 0 | 3.1480937 | -165.65 | 0 | 0 | decenter first |
| 8 | 0 | -5.6123791 | -177.13 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints the coefficient of x^2 y^3 of free-form surface 1 as 9.9001e-05. With it the
  picture is not sharp. With 9.9001e-06 it is, and so this is used.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.021 mm (rms diameter).
- Focal length: the patent prints none for this example. 24.32 mm was traced with a ray close to
  the axial ray (in y it is 25.66 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
