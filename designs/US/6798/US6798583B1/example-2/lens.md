# Projection lens with freeform prisms, 23.78 mm

- lens: US6798583B1/example-2
- source: US6798583B1
- example: Example 2, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 23.78
- half_field_deg: 20.8
- wavelength_um: 0.58756
- reading: AI

## Description

A small projection lens for a mirror chip or a reflecting liquid crystal chip. The light is folded
in plastic or glass prisms with free curved faces. The table runs backwards, from the screen to
the chip. By Olympus, from the patent "Projection optical apparatus".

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
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1200 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter 7.
- Fields, field angle in deg as (x, y): (0, 0), (-9.163, 9.163), (9.163, -9.163), (12.138,
  12.138), (3.078, 20.626), (20.626, 3.078).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | sphere | 11.56 | 6.11 | 1.4875 / 70.4 | surface 2 in the patent |
| 3 | sphere | 8.02 | 1.78 | air | surface 3 in the patent |
| 4 | sphere | 8.71 | 1.91 | 1.5092 / 59.3 | surface 4 in the patent |
| 5 | sphere | 9.03 | 13.76 | air | surface 5 in the patent |
| 6 | sphere | infinity | 1.42 | air | stop, surface 6 in the patent |
| 7 | XY polynomial | infinity | 29.71 | 1.4924 / 57.6 | surface 7 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -20.6698261 | mirror | mirror inside the prism, surface 8 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 25.2958216 | mirror | mirror inside the prism, surface 9 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 2.48 | air | surface 10 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 7 | surface 9 | surface 11 | surface 13 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.016269 | -0.005589 | 0.0049701 | 0.019707 |
| x^0 y^2 | -0.013958 | -0.0042159 | 0.004876 | 0.02128 |
| x^2 y^1 | 0.0012005 | 7.240400E-05 | 2.657000E-05 | 2.843600E-04 |
| x^0 y^3 | 1.658700E-04 | 2.652000E-05 | -9.754000E-06 | -4.689800E-05 |
| x^4 y^0 |  | -4.347100E-07 | -5.831900E-07 |  |
| x^2 y^2 |  | -1.417200E-06 | -8.700700E-07 |  |
| x^0 y^4 |  | -1.254200E-06 | -1.278000E-06 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 8 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 10 | 0 | 8.5617223 | 45 | 0 | 0 | decenter first |
| 12 | 0 | -10.4778724 | 22.5 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 0 | 0 | -45 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image. They meet within 0.046 to 0.248 mm (rms
  diameter). For the two corners of the screen that lie 21 degrees off the axis the ray through the
  middle of the stop does not pass surface 3, and at 17 degrees about a third of the full aperture
  is lost there.
- Focal length: the patent prints none for this example. 23.78 mm was traced with a ray close to
  the axial ray (in y it is 23.48 mm).
- A face that is used more than once has a row for each pass.
- Fields: from the size of the screen, 730.0 mm x 547.5 mm at 1,200 mm. The chip is 13.61 mm x
  10.21 mm.
- The screen is turned by 45 degrees about the axis against the prism, so the fields are too.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
