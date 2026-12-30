# Folded zoom lens with freeform mirrors, 2.0x

- lens: US6639729B2/embodiment-13
- source: US6639729B2
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 8.69
- half_field_deg: 31.3
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small video camera. The light goes through blocks of glass, or past mirrors in
air, with curved mirrors that are tilted and have no axis of symmetry, only a plane. The blocks
move along one direction to zoom. By Canon, from the patent "Reflecting type of zoom lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle in the plane of the drawing, all
  from surface 1. The angle turns counterclockwise, from z towards +y. The shifts, tilts and
  distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent gives a surface as z = the sum of C_mn x^m y^n, with C_02 for y²,
  C_20 for x², C_21 for x²y and so on. There is no base curve (radius infinity).
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 35, plane.

| position | d12 | d23 | d34 | entrance pupil diameter | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 9.4 | 15.55 | 12.4 | 2.0 | 31.3 | 20.0 | 26.0 |
| 2 | 11.15 | 8.58 | 17.62 | 2.5 | 24.6 | 15.3 | 20.1 |
| 3 | 8.46 | 2.43 | 26.46 | 3.0 | 16.9 | 10.3 | 13.7 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | air | stop, surface 1 in the patent |
| 2 | sphere | infinity | 5 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -7.8935222 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 7.83 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | -5 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 4.414738 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | d12 | air | surface 7 in the patent |
| 13 | sphere | infinity | 5 | 1.51633 / 64.15 | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -7.8935222 | mirror | mirror inside the prism, surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 7.83 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | -5 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 4.414738 | mirror | mirror inside the prism, surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | d23 | air | surface 13 in the patent |
| 24 | sphere | infinity | 5 | 1.51633 / 64.15 | surface 14 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | -7.8935222 | mirror | mirror inside the prism, surface 15 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity | 7.83 | mirror | mirror inside the prism, surface 16 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity | -5 | mirror | mirror inside the prism, surface 17 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | infinity | 4.414738 | mirror | mirror inside the prism, surface 18 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | infinity | d34 | air | surface 19 in the patent |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 10 | surface 15 | surface 21 | surface 26 | surface 32 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0264466 | 0.0106374 | -0.00771705 | 0.00285032 | -0.00882361 | 0.0159192 |
| x^0 y^2 | -0.0171821 | 0.00925173 | -0.00925352 | 0.0107705 | -0.00689123 | 0.00838005 |
| x^2 y^1 | -3.086470E-06 | -1.753790E-04 | 2.245770E-04 | -4.048760E-04 | 9.359620E-05 | -7.120860E-04 |
| x^0 y^3 | -1.108590E-04 | 1.066410E-04 | -1.274150E-04 | 6.490260E-06 | 2.192770E-05 | -2.389160E-06 |
| x^4 y^0 | -7.072450E-06 | -1.113390E-05 | -4.544050E-06 | 2.281140E-06 | 5.460670E-06 | 5.506670E-06 |
| x^2 y^2 | -8.737920E-05 | -7.097890E-06 | 9.850410E-06 | -3.441750E-06 | -3.396630E-06 | 1.693860E-05 |
| x^0 y^4 | -7.447560E-06 | 1.005770E-07 | -2.040740E-06 | 1.780010E-05 | -4.515580E-07 | -2.193740E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -28 | 0 | 0 | decenter first |
| 5 | 0 | -4.1952838 | 28 | 0 | 0 | decenter first |
| 7 | 0 | -11.61 | 0 | 0 | 0 | decenter first |
| 9 | 0 | -7.41 | -28 | 0 | 0 | decenter first |
| 11 | 0 | -2.3473578 | 28 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 28 | 0 | 0 | decenter first |
| 16 | 0 | 4.1952838 | -28 | 0 | 0 | decenter first |
| 18 | 0 | 11.61 | 0 | 0 | 0 | decenter first |
| 20 | 0 | 7.41 | 28 | 0 | 0 | decenter first |
| 22 | 0 | 2.3473578 | -28 | 0 | 0 | decenter first |
| 25 | 0 | 0 | -28 | 0 | 0 | decenter first |
| 27 | 0 | -4.1952838 | 28 | 0 | 0 | decenter first |
| 29 | 0 | -11.61 | 0 | 0 | 0 | decenter first |
| 31 | 0 | -7.41 | -28 | 0 | 0 | decenter first |
| 33 | 0 | -2.3473578 | 28 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center1 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 1, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y1 | image height in y, mean of the two sides | position 1, fields (0, 26) and (0, -26) | 4.0 | mm | 0.2 | printed | image size and angle of view |
| height_x1 | image height in x | position 1, field (20, 0) | 3.0 | mm | 0.15 | printed | image size and angle of view |
| center2 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 2, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y2 | image height in y, mean of the two sides | position 2, fields (0, 20.1) and (0, -20.1) | 4.0 | mm | 0.2 | printed | image size and angle of view |
| height_x2 | image height in x | position 2, field (15.3, 0) | 3.0 | mm | 0.15 | printed | image size and angle of view |
| center3 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 3, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y3 | image height in y, mean of the two sides | position 3, fields (0, 13.7) and (0, -13.7) | 4.0 | mm | 0.2 | printed | image size and angle of view |
| height_x3 | image height in x | position 3, field (10.3, 0) | 3.0 | mm | 0.15 | printed | image size and angle of view |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Misprint: C02 of surface 3 is printed as +0.0171821. With -0.0171821 all positions are sharp,
  with the printed sign none is.
- Check: rays with the printed stop size were traced for all fields and positions. They meet
  within 0.016 to 0.087 mm (rms diameter).
- Focal length: the patent prints none for this one. Traced with rays close to the middle ray it
  is 8.69 mm in x and 8.78 mm in y at the wide end, 16.73 and 16.76 mm at the long end.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
