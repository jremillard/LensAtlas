# Eyepiece for a head-worn display with a prism and two reflections, 18.1 mm

- lens: US6480337B2/example-2
- source: US6480337B2
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 3
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 18.1
- half_field_deg: 17.3
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism with free-form faces, a sheet of
polarizer, a wedge with one curved face and the cover glass of the display. The table runs
backwards, from the eye to the display. By Canon, from the patent "Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and a tilt angle, from the middle of the
  pupil. The shifts, tilts and distances here were calculated from these numbers.
- Off-axis conic: z = A / B, with A = (a+b) (y² cos² t + x²) and B = 2 a b cos t [1 + (b-a) y sin
  t / (2ab) + sqrt(1 + (b-a) y sin t / (ab) - y²/(ab) - (4ab cos² t + (a+b)² sin² t) x² / (4 a² b²
  cos² t))]. It is a piece of a conic with its two foci at the distances a and b from the vertex,
  seen from a point beside the axis. The sum of the coefficients times x^m y^n is added. The
  numbers a, b and t stand in the table of the coefficients.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.6), (0, -10.6), (14, 0), (14, 10.6), (14,
  -10.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 22.097 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | off-axis conic | infinity | 5.8938772 | 1.5709 / 33.8 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | off-axis conic | infinity | -5.6874559 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | off-axis conic | infinity | 4.5867977 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | off-axis conic | infinity | 0.9996819 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.1998122 | 1.49 / 50 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0.3004677 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | 70 | 6.4214095 | 1.56 / 61 | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0.6509324 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 0.6239142 | 1.574 / 55 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| a | -624.9609 | -47.31264 | -624.9609 | 1787.182 |
| b | -483.0918 | -39.59298 | -483.0918 | 278.9322 |
| t (deg) | 76.561 | -31.945 | 76.561 | -84.177 |
| x^2 y^0 | -0.005245 | -0.0018636 | -0.005245 | 0.0054887 |
| x^0 y^2 | -0.0012865 | -2.888900E-04 | -0.0012865 | 0.022738 |
| x^2 y^1 | 3.045300E-05 | -3.332000E-05 | 3.045300E-05 | -5.963000E-04 |
| x^0 y^3 | 3.100500E-04 | -1.493300E-04 | 3.100500E-04 | -0.0074198 |
| x^4 y^0 | -7.598800E-06 | -2.959600E-06 | -7.598800E-06 | -2.903600E-04 |
| x^2 y^2 | -3.997800E-05 | -7.941600E-06 | -3.997800E-05 | 2.727800E-04 |
| x^0 y^4 | -1.712200E-05 | -5.630700E-06 | -1.712200E-05 | -0.0030192 |
| x^4 y^1 | -1.954400E-06 | -3.870200E-07 | -1.954400E-06 | 1.678600E-05 |
| x^2 y^3 | 4.338800E-07 | 8.754200E-07 | 4.338800E-07 | 5.482300E-05 |
| x^0 y^5 | 6.540900E-07 | 1.264800E-06 | 6.540900E-07 | 1.440500E-04 |
| x^6 y^0 | -3.037000E-08 | -1.083000E-08 | -3.037000E-08 | 5.697000E-07 |
| x^4 y^2 | -7.019800E-08 | -4.547700E-09 | -7.019800E-08 | 1.829900E-06 |
| x^2 y^4 | 1.917000E-08 | -7.761000E-08 | 1.917000E-08 | -6.448000E-06 |
| x^0 y^6 | -9.279500E-08 | -9.441300E-08 | -9.279500E-08 | 6.069000E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.705 | -2.03 | 0 | 0 | decenter first |
| 4 | 0 | -0.8983412 | 26.12 | 0 | 0 | decenter first |
| 6 | 0 | -1.7881976 | -26.12 | 0 | 0 | decenter first |
| 8 | 0 | 12.4473347 | -55.14 | 0 | 0 | decenter first |
| 10 | 0 | -0.0000288 | -11.48 | 0 | 0 | decenter first |
| 12 | 0 | -0.0002744 | 0 | 0 | 0 | decenter first |
| 14 | 0 | 0.0004182 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 5.074015 | 29.95 | 0 | 0 | decenter first |
| 18 | 0 | 0.0000119 | 0 | 0 | 0 | decenter first |
| 20 | 0 | -0.0001253 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| picture_y | height of the picture in y | from the axial ray of the field (0, -10.6) to that of (0, 10.6), at the image | 6.18 | mm | 0.1 | printed | text, below the table, screen size Ly |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The parts that only light up the display (the illumination lens, the lamp and its polarizer) are
  left out.
- The patent prints the field only in y, 21.2 degrees in all. The field in x is chosen so that the
  picture is 4:3.
- C04 of surface S2 is printed as "-15.6307E - 06", with two digits before the point as in no
  other number. It is read as -5.6307E-06. With it the light spots at the upper and lower edge of
  the picture shrink from 0.4 to 0.1 mm and the picture is 6.2 mm high; the patent prints 6.18 mm.
- The base shape of the faces is an off-axis part of a conic. The patent prints 1/a and 1/b under
  the names a and b. Its formula lacks the term y²/(a b) under the root; with this term the light
  spots are smaller, so it is used.
- The printed place of the display is not the middle of the picture: the picture lies from y =
  -9.8 to -3.6 mm on it.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.083 to
  0.141 mm (rms diameter).
- Focal length: the patent prints none for this example. 18.10 mm was traced with a ray close to
  the axial ray (in y it is 17.48 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
