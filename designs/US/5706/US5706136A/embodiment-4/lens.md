# Eyepiece for a display worn on the head, free-form prism, f = 25 mm, embodiment 4

- lens: US5706136A/embodiment-4
- source: US5706136A
- example: Embodiment 4, Table 7 in text.md
- type: eyepiece for a head-mounted display, freeform prism
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 25
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece by Canon for a display worn on the head, traced from the eye to the display. A prism
has three free-form faces. The light passes the front face, is reflected by the far mirror, then
inside the front face, and leaves through the third face. It is stronger in x than in y, so a
display with narrow pixels looks right.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle A from the pupil. The angle
  turns counterclockwise in the plane of the drawing. The shifts, tilts and distances here were
  calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent gives the shape in ten Zernike terms. The powers of x and y here
  were calculated from them.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given.
- Field: not given.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 20.5792923 | air | stop, surface 0 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -272.7768685 | -1.1527307 | 1.4917 / 57 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -73.2600733 | 1.1258183 | mirror | mirror inside the prism, surface 1 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -272.7768685 | 7.8361333 | mirror | mirror inside the prism, surface 2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.1054543 | air | surface 3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 49 | 2.536 | 49 | 0 |
| x^0 y^1 | 2.849178E-05 | 3.322951E-05 | 2.849178E-05 | 0.00121579 |
| x^2 y^0 | 7.873840E-04 | -0.00179109 | 7.873840E-04 | -0.0376257 |
| x^0 y^2 | 0.00205093 | 0.00157364 | 0.00205093 | 0.00117018 |
| x^2 y^1 | -2.055009E-04 | -1.645934E-04 | -2.055009E-04 | 7.916052E-04 |
| x^0 y^3 | 1.154413E-05 | -1.162625E-05 | 1.154413E-05 | -0.00269941 |
| x^4 y^0 | 3.460300E-06 | 3.860900E-06 | 3.460300E-06 | 4.453600E-05 |
| x^2 y^2 | 1.662000E-07 | 7.823400E-06 | 1.662000E-07 | 1.305360E-04 |
| x^0 y^4 | 3.371000E-07 | -2.454300E-06 | 3.371000E-07 | -3.000000E-05 |
| x^4 y^1 | -1.997500E-07 | -5.398000E-08 | -1.997500E-07 | -6.162000E-06 |
| x^2 y^3 | 1.025800E-07 | -4.748000E-08 | 1.025800E-07 | 2.640000E-06 |
| x^0 y^5 | -2.439000E-08 | 7.099600E-08 | -2.439000E-08 | 7.042000E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -13.7100574 | -4.64 | 0 | 0 | decenter first |
| 4 | 0 | 0.3745038 | 39.74 | 0 | 0 | decenter first |
| 6 | 0 | 0.4489703 | -39.74 | 0 | 0 | decenter first |
| 8 | 0 | 32.4608007 | -60.46 | 0 | 0 | decenter first |
| 10 | 0 | 0.0258128 | 11.68 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_height | image height y divided by the tangent of the field angle | field (0, 10) | 25 | mm | 1 | printed | table, f |
| x_height | image height x divided by the tangent of the field angle | field (13, 0) | 18.9 | mm | 0.8 | printed | table, fx |

## Printed but not compared

- The local radii of face S2 at six points (even-numbered tables): several were compared with the
  shape used here, and they agree.

## Notes

- Check: rays were traced to the image for all fields with a pupil of 4 mm. They meet within 0.042
  to 0.072 mm (rms diameter).
- The patent writes the faces with ten Zernike terms c_1 to c_10, but its formula is only a
  picture in the text. They were read as the terms Z4, Z5, Z9, Z10, Z11, Z12, Z13, Z19, Z20 and
  Z21 of Code V with r in mm. This is proved: the local radii of face S2, which the patent prints
  at six points, follow from it at every point that was compared, and the light comes together on
  the display. The terms were changed into powers of x and y, and their constant part was put into
  the place of the face.
- Field: the patent names the angles ω and η but gives no values. The check used 10 degrees in y
  and 13 degrees in x. The size of the pupil is not given either; 4 mm was used.
- With parallel light the picture is not at its sharpest. It is best for a picture that the eye
  sees about 2 m away.
- The Abbe number is not printed. 57 is the usual value for acrylic, the plastic with the index
  1.4917.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
