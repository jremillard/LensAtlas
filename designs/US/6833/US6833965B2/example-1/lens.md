# Eyepiece for a head-worn display with a freeform prism, 24.93 mm

- lens: US6833965B2/example-1
- source: US6833965B2
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 24.93
- half_field_deg: 16.7
- wavelength_um: 0.58756
- reading: AI

## Description

One prism with free curved faces in front of the eye, and a small display. The patent compares
prisms of glasses with a high and a low index. By Olympus, from the patent "Optical element using
organic-inorganic composite material".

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 1.
- Entrance pupil diameter 6.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.2), (0, -10.2), (13.5, 0), (13.5, 10.2),
  (13.5, -10.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -465.41 | 10.0922383 | 1.7 / 50 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -13.0403724 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -465.41 | 8.4175601 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.8599088 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 4.085300E-06 | -3.627600E-09 |
| 7 | 0 | 4.085300E-06 | -3.627600E-09 |

| term | surface 5 | surface 9 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.0076069 | 0.010956 |
| x^0 y^2 | -0.0064071 | 0.0054778 |
| x^2 y^1 | -2.457500E-05 | 2.011300E-04 |
| x^0 y^3 | 7.726000E-06 | -5.653900E-04 |
| x^4 y^0 | 1.130400E-06 | -5.601000E-05 |
| x^2 y^2 | 3.247700E-06 | -1.271100E-04 |
| x^0 y^4 | 3.134500E-06 | 1.165700E-05 |
| x^4 y^1 | -1.302200E-09 | 4.393800E-06 |
| x^2 y^3 | 6.251500E-08 | 5.744400E-06 |
| x^0 y^5 | 2.732500E-08 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.89 | -11.37 | 0 | 0 | decenter first |
| 4 | 0 | -9.2613836 | 24.72 | 0 | 0 | decenter first |
| 6 | 0 | 4.192277 | -24.72 | 0 | 0 | decenter first |
| 8 | 0 | 7.7220775 | -61.61 | 0 | 0 | decenter first |
| 10 | 0 | -3.9058379 | 29.87 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (13.5, 0) | 5.5875 | mm | 0.28 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 10.2) | 4.191 | mm | 0.34 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints the coefficient of x^2 y^0 of free-form surface 1 as 0.0076069. With it the
  picture is not sharp. With -0.0076069 it is, and so this is used.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.005 to
  0.042 mm (rms diameter).
- Focal length: the patent prints none for this example. 24.93 mm was traced with a ray close to
  the axial ray (in y it is 23.87 mm).
- A face that is used more than once has a row for each pass.
- The table gives an object distance of -1000: the display is seen as a virtual picture 1 m in
  front of the eye. In the table here, which runs from the eye to the display, the light therefore
  comes to surface 1 as if it ran together towards that picture. The spots prove this sign: they
  are more than ten times as large with the other one.
- Aperture: the pupil in the patent is an oval, 12 mm wide in x and 6 mm high in y. The smaller
  number is used here.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
