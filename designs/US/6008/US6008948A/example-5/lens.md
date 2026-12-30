# Telescope whose eyepiece is an upright picture prism, freeform, 5.5x

- lens: US6008948A/example-5
- source: US6008948A
- example: Example 5, in text.md
- type: telescope, folded
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 2.7
- wavelength_um: 0.58756
- reading: AI

## Description

A small telescope, one side of a pair of binoculars. A cemented doublet is the objective. Two
plastic prisms with free curved faces turn the picture upright and work as the eyepiece as well.
By Olympus, from the patent "Prism optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as X, Y, Z and the angle alpha, from the vertex of the
  first free-form surface. A surface without them stands at the distance printed for the one
  before. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 12.
- Fields, field angle in deg as (x, y): (0, 0), (0, 1.635), (0, -1.635), (2.18, 0), (2.18, 1.635),
  (2.18, -1.635).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 40.2088 | 2.85 | 1.57135 / 53 | stop, surface 1 in the patent |
| 2 | sphere | -26.8363 | 1 | 1.62004 / 36.3 | surface 2 in the patent |
| 3 | sphere | -208.6676 | 32.04 | air | surface 3 in the patent |
| 4 | XY polynomial | infinity | 11.0133 | 1.5254 / 55.78 | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -11.7524218 | mirror | mirror inside the prism, surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | -18.1942959 | mirror | mirror inside the prism, roof, taken as a plane, surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 11.0133 | mirror | mirror inside the prism, surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 4.7429516 | air | surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 9.054672 | 1.5254 / 55.78 | surface 9 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -13.1535138 | mirror | mirror inside the prism, surface 10 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 8.8936309 | mirror | mirror inside the prism, surface 11 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | XY polynomial | infinity | 47 | air | surface 12 in the patent |
| 21 | sphere | infinity | -1000 | air | exit pupil, the place of the eye, surface 13 in the patent |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 10 | surface 12 | surface 14 | surface 16 | surface 18 | surface 20 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0054601 | 0.0067137 | 0.0054601 | 0.0067137 | 0.0065488 | 0.0041449 | 0.0065488 | -0.042969 |
| x^0 y^2 | -0.005117 | -3.539500E-04 | -0.005117 | -3.539500E-04 | 0.0065279 | -0.0015323 | 0.0065279 | 0.010168 |
| x^2 y^1 | -7.052400E-05 | 5.062600E-05 | -7.052400E-05 | 5.062600E-05 | -2.776800E-04 | -6.664900E-04 | -2.776800E-04 | -1.699000E-04 |
| x^0 y^3 | 8.834800E-05 | 2.428800E-05 | 8.834800E-05 | 2.428800E-05 | 3.155400E-05 | -3.393200E-05 | 3.155400E-05 | 0.00127 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 43.041 | 0 | 0 | decenter first |
| 7 | 0 | 10.9750962 | -116.5822 | 0 | 0 | decenter first |
| 9 | 0 | 4.9630539 | 73.5412 | 0 | 0 | decenter first |
| 11 | 0 | 0 | 43.041 | 0 | 0 | decenter first |
| 13 | 0 | 4.4292235 | 9.118 | 0 | 0 | decenter first |
| 15 | 0 | -11.6560738 | 25.1802 | 0 | 0 | decenter first |
| 17 | 0 | 6.6959851 | -25.1802 | 0 | 0 | decenter first |
| 19 | 0 | 11.448674 | -52.159 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.5 | printed | place of the image in the table |
| magnification | angular magnification in x, sign left out: tangent of the angle at the exit pupil over the tangent in front | (2.18, 0) | 5.5 |  | 0.28 | printed | text, description of the examples ("about") |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- One face of the prisms is a roof of two planes. The patent gives it as one plane, and so it is
  here. The roof only swaps left and right in the picture.
- Field: the text calls 4.36 and 3.27 degrees half angles, but they are full angles: the printed
  angles of view behind the eyepiece are full angles too, and both agree with the printed
  magnification only this way.
- The light leaves the telescope as if it came from a virtual picture 1 m away, as the patent
  says. The image surface stands there, 1 m in front of the exit pupil, and the last thickness is
  negative.
- Check: rays were traced for all fields. In the virtual picture they meet within 2.0 to 12.3 mm
  (rms diameter), which is 2.0 to 12.3 thousandths of a radian for the eye.
- A face that is used more than once has a row for each pass.
- The exponent of C_5 of free-form surface 5 is damaged in the text ("10^-z"). It is taken as
  1.0168E-02; with it the picture is sharp and the magnification is as printed.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
