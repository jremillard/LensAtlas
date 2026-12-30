# Zoom lens of two freeform prisms, the second turns to zoom, 53 to 28 degrees wide

- lens: US6760164B2/example-1
- source: US6760164B2
- example: example 1
- type: zoom lens
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small camera made of only two plastic or glass blocks with curved faces. The
light is reflected twice in the first block, which makes a small picture between the blocks. The
second block pictures it again on the sensor of 3.2 x 2.4 mm. To zoom, the second block turns
about the picture in between, so that the light meets other parts of its faces. No lens moves
along the axis. By Olympus, from the patent "Optical system".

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
- The patent gives the place and the tilt of the surfaces 2 to 6 in the axes of the stop, and
  those of the later surfaces in the axes of surface 6, the place of the picture in between. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j: C4 is for x², C6 for y², C8 for x²y,
  C10 for y³ and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, diameter 1.15.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.34), (0, -20.34), (26.31, 0), (26.31,
  20.34), (26.31, -20.34).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 23, plane.

| position | a10 | half field x (deg) | half field y (deg) |
|---|---|---|---|
| 1 | -132.37 | 26.31 | 20.34 |
| 2 | -137.43 | 19.09 | 14.55 |
| 3 | -142.77 | 13.89 | 10.5 |

Position 1 is the wide end, 3 the telephoto end. a10 is the tilt about x of the coordinate break 10 in deg. The fields of the other positions are made in the same way from their half fields.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 1.9917945 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -4.5086115 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 4.6736575 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 4.6312048 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -3.59 | air | place of the image in between, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -8.639994 | 1.4924 / 57.6 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 7.4843538 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -8.7789096 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 5.6509639 | mirror | mirror inside the prism, surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 1.8357423 | air | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 13 | surface 15 | surface 17 | surface 19 | surface 21 |
|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.028093 | 0.016602 | 0.039966 | 0.0033696 | -0.081845 | 0.01437 | 0.001512 | 0.041063 | 0.10738 |
| x^0 y^2 | -0.034693 | 0.0022602 | 0.014198 | -0.013272 | -0.043366 | 0.01045 | -0.0029647 | 0.020688 | -0.024596 |
| x^2 y^1 | -0.01096 | 0.0021554 | 0.0010166 | -0.0037242 | -0.0015077 | 0.0013843 | 0.0047908 | 0.0021827 | -0.0095481 |
| x^0 y^3 | 8.510000E-05 | 6.363400E-04 | 4.703500E-04 | 0.0083035 | -0.0040125 | 7.229900E-05 | 4.988500E-04 | 0.0018263 |  |
| x^4 y^0 |  | -3.906500E-04 | -4.968500E-05 | -3.133600E-04 | 1.439900E-04 | 1.930700E-06 | 8.495900E-04 | 7.011800E-05 |  |
| x^2 y^2 |  | 6.341300E-04 | -8.352400E-05 | -2.568800E-04 | -4.526900E-04 | -1.492100E-04 | 4.362500E-04 | 6.489800E-05 |  |
| x^0 y^4 |  | 9.251200E-05 | 1.020000E-05 | 0.0011044 | -2.480100E-04 | -1.407100E-05 | 4.658900E-05 | 2.972000E-06 |  |
| x^4 y^1 |  | -4.978600E-04 | 1.284700E-05 | 1.072900E-04 | 3.444100E-05 | 4.160300E-06 | 2.037400E-04 | 8.509500E-06 | -0.0013792 |
| x^2 y^3 |  | -1.222600E-04 | 5.859000E-06 | 9.668200E-05 | 9.196800E-05 | 6.428400E-06 | 4.206600E-05 | 4.244000E-08 | -4.689600E-04 |
| x^0 y^5 |  | 9.117800E-06 | 2.624800E-06 | 1.073100E-04 | 1.338200E-06 | -7.877000E-07 | 1.405300E-06 | 2.624500E-07 | -1.151500E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -26 | 0 | 0 | decenter first |
| 4 | 0 | -0.6154305 | 56.15 | 0 | 0 | decenter first |
| 6 | 0 | 3.660727 | -14.52 | 0 | 0 | decenter first |
| 8 | 0 | 6.3437785 | -58.2 | 0 | 0 | decenter first |
| 10 | 0 | -0.560751 | a10 | 0 | -180 | decenter first |
| 12 | 0 | 2.12 | 47.43 | 0 | 0 | decenter first |
| 14 | 0 | -1.7042896 | -46.38 | 0 | 0 | decenter first |
| 16 | 0 | 5.2880382 | 9.1 | 0 | 0 | decenter first |
| 18 | 0 | 8.5771642 | 18.5 | 0 | 0 | decenter first |
| 20 | 0 | 2.7341557 | -10.56 | 0 | 0 | decenter first |
| 22 | 0 | 0.7890185 | -23.15 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx_1 | focal length for angles in x: shift of the middle ray on the image divided by the slope of the light | position 1, middle of the field | 3.138 | mm | 0.2 | printed | table of Fx and Fy |
| fy_1 | focal length for angles in y: shift of the middle ray on the image divided by the slope of the light | position 1, middle of the field | 3.102 | mm | 0.55 | printed | table of Fx and Fy |
| fx_2 | focal length for angles in x: shift of the middle ray on the image divided by the slope of the light | position 2, middle of the field | 3.867 | mm | 0.1 | printed | table of Fx and Fy |
| fy_2 | focal length for angles in y: shift of the middle ray on the image divided by the slope of the light | position 2, middle of the field | 4.075 | mm | 0.13 | printed | table of Fx and Fy |
| fx_3 | focal length for angles in x: shift of the middle ray on the image divided by the slope of the light | position 3, middle of the field | 4.63 | mm | 0.1 | printed | table of Fx and Fy |
| fy_3 | focal length for angles in y: shift of the middle ray on the image divided by the slope of the light | position 3, middle of the field | 4.943 | mm | 0.1 | printed | table of Fx and Fy |

## Printed but not compared

- Curves of the lateral aberrations and drawings of the distortion in figures of the patent.
- F-numbers: they are the focal length of the table divided by the 1.15 mm of the stop.

## Notes

- The headings of the tables of field angles and focal lengths are printed in the order telephoto,
  standard, wide-angle, but the numbers run from wide-angle to telephoto.
- The number that the patent calls focal length in its other table (3.24 to 6.47 mm) is half the
  picture width divided by the tangent of the half field.
- Only the tilt of surface 6 changes. All later surfaces, the image too, turn with it.
- Check, position 1: light that fills the stop meets on the image within 0.002 to 0.022 mm (rms
  diameter), at the middle, the edges and the corners. The half picture measures 1.66 x 1.21 mm,
  the sensor 1.6 x 1.2 mm.
- Check, position 2: light that fills the stop meets on the image within 0.004 to 0.009 mm (rms
  diameter), at the middle, the edges and the corners. The half picture measures 1.37 x 1.03 mm,
  the sensor 1.6 x 1.2 mm.
- Check, position 3: light that fills the stop meets on the image within 0.004 to 0.006 mm (rms
  diameter), at the middle, the edges and the corners. The half picture measures 1.15 x 0.89 mm,
  the sensor 1.6 x 1.2 mm.
- Small distortions of the picture are left in the design. FIGS. 14 to 16 of the patent show them
  for example 4.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
