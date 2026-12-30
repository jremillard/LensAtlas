# Eyepiece for a display worn on the head, free-form prism, f = 25 mm, embodiment 1

- lens: US5706136A/embodiment-1
- source: US5706136A
- example: Embodiment 1, Table 1 in text.md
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
inside the front face, and leaves through the third face.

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
| 1 | sphere | infinity | 20.5292521 | air | stop, surface 0 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -331.2355084 | 3.4489573 | 1.4917 / 57 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | -76.9230769 | 2.9711426 | mirror | mirror inside the prism, surface 1 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | -331.2355084 | 9.1067942 | mirror | mirror inside the prism, surface 2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.9664887 | air | surface 3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 28.93 | 3.357 | 28.93 | 0 |
| x^0 y^1 | 1.276718E-05 | 2.181470E-05 | 1.276718E-05 | 1.234473E-04 |
| x^2 y^0 | 0.00497113 | -8.933947E-04 | 0.00497113 | -0.0230666 |
| x^0 y^2 | -0.00197938 | 0.00138627 | -0.00197938 | -0.00836144 |
| x^2 y^1 | -3.906583E-04 | -1.543960E-04 | -3.906583E-04 | -5.768868E-04 |
| x^0 y^3 | 1.047345E-04 | 7.786908E-06 | 1.047345E-04 | -5.829000E-05 |
| x^4 y^0 | -1.307840E-06 | -2.040720E-06 | -1.307840E-06 | 2.138000E-06 |
| x^2 y^2 | 5.213760E-06 | 7.402080E-06 | 5.213760E-06 | 1.759560E-04 |
| x^0 y^4 | -6.352000E-07 | -1.597200E-06 | -6.352000E-07 | -1.247420E-04 |
| x^4 y^1 | -3.537100E-07 | 9.306000E-08 | -3.537100E-07 | -3.437500E-06 |
| x^2 y^3 | -8.220000E-09 | -3.288000E-08 | -8.220000E-09 | -2.869000E-06 |
| x^0 y^5 | -6.670000E-09 | 6.638000E-08 | -6.670000E-09 | 7.166900E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -20.5600038 | -0.29 | 0 | 0 | decenter first |
| 4 | 0 | 11.5127574 | 30.99 | 0 | 0 | decenter first |
| 6 | 0 | -11.6452223 | -30.99 | 0 | 0 | decenter first |
| 8 | 0 | 39.7808126 | -54.08 | 0 | 0 | decenter first |
| 10 | 0 | 3.3715127 | 4.37 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_height | image height y divided by the tangent of the field angle | field (0, 10) | 25 | mm | 1 | printed | table, f |

## Printed but not compared

- The local radii of face S2 at six points (even-numbered tables): several were compared with the
  shape used here, and they agree.

## Notes

- Check: rays were traced to the image for all fields with a pupil of 4 mm. They meet within 0.130
  to 0.176 mm (rms diameter).
- The patent writes the faces with ten Zernike terms c_1 to c_10, but its formula is only a
  picture in the text. They were read as the terms Z4, Z5, Z9, Z10, Z11, Z12, Z13, Z19, Z20 and
  Z21 of Code V with r in mm. This is proved: the local radii of face S2, which the patent prints
  at six points, follow from it at every point that was compared, and the light comes together on
  the display. The terms were changed into powers of x and y, and their constant part was put into
  the place of the face.
- Field: the patent names the angles ω and η but gives no values. The check used 10 degrees in y
  and 13 degrees in x. The size of the pupil is not given either; 4 mm was used.
- With parallel light the picture is not at its sharpest. It is best for a picture that the eye
  sees about 0.5 m away.
- The Abbe number is not printed. 57 is the usual value for acrylic, the plastic with the index
  1.4917.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
