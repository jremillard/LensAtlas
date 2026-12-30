# Imaging spectrometer for a satellite with Schmidt mirrors and one prism, 15 degrees

- lens: US4497540A/table-2
- source: US4497540A
- example: table II
- type: spectrometer
- elements: 8
- surfaces: sphere, conic, freeform XY polynomial, mirror, tilted and decentered
- materials: glass name
- configurations: 1
- object: infinity
- half_field_deg: 7.5
- wavelength_um: 0.58756
- reading: AI

## Description

A spectrometer that pictures a strip of the Earth from a satellite. The first corrector mirror and
a large sphere throw the picture on a small curved mirror, which is the slit. The light goes back
to the large sphere, over a flat mirror and through a thin prism to a second corrector mirror, and
the same way back. At the end the slit is pictured on a curved detector, each color a little
higher. By NASA, from the patent "Optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the tilt of each mirror and the distances along the axis. The shifts, tilts and
  distances between the surfaces here were calculated from them. The light comes in along z.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the terms as d_2 (d_7 x² + y²)² + d_3 (d_8 x² + y²)³ and so
  on. They were multiplied out here. K is 0 for these surfaces.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: not given in the text. Use an entrance pupil of 200 mm for drawings.
- Fields, field angle in deg as (x, y): (0, 0), (3.75, 0), (7.5, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 24, sphere with the radius 2003.3.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | plane across the light that comes in |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -2749690 | -3983.4133786 | mirror | stop |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | 3994.422 | 1994.279 | mirror | surface 38 in the patent |
| 6 | sphere | 1989.962 | -1994.279 | mirror | surface 40 in the patent, the slit |
| 7 | conic | 3994.422 | 1900 | mirror | surface 38 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | -2063.0590938 | mirror | surface 44 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -9.9992259 | SK3 | surface 46a in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -9.9992259 | air | surface 46b in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | 249911 | 9.991878 | mirror | surface 48 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 9.9992259 | SK3 | surface 46b in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 2074.2624266 | air | surface 46a in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | -1889.5916012 | mirror | surface 44 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | conic | 3994.422 | 1967.842 | mirror | surface 38 in the patent |
| 24 | sphere | 2003.3 |  |  | surface 52 in the patent, image |

SK3 is a glass of Schott.

| surface | K | A4 |
|---|---|---|
| 7 | -0.0031765 | 0 |
| 23 | -0.0031765 | 0 |

| term | surface 3 | surface 15 |
|---|---|---|
| K | 0 | 0 |
| x^4 y^0 | 1.984581E-12 | -3.854504E-12 |
| x^2 y^2 | 3.953279E-12 | -7.717025E-12 |
| x^0 y^4 | 1.968729E-12 | -3.862525E-12 |
| x^6 y^0 |  | -1.614832E-20 |
| x^4 y^2 |  | -4.849534E-20 |
| x^2 y^4 |  | -4.854577E-20 |
| x^0 y^6 |  | -1.619875E-20 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -3 | 0 | 0 | decenter first |
| 4 | 0 | -208.7618491 | -3 | 0 | 0 | decenter first |
| 8 | 0 | 0 | 6 | 0 | 0 | decenter first |
| 10 | 0 | 216.8362484 | 5.2871 | 0 | 0 | decenter first |
| 12 | 0 | 0.1244213 | 1.4258 | 0 | 0 | decenter first |
| 14 | 0 | -0.1244213 | -3.0223 | 0 | 0 | decenter first |
| 16 | 0 | -0.4029572 | 3.0223 | 0 | 0 | decenter first |
| 18 | 0 | 0.1244213 | -1.4258 | 0 | 0 | decenter first |
| 20 | 0 | -25.8102431 | -5.2871 | 0 | 0 | decenter first |
| 22 | 0 | -198.6040802 | -6 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x_s | the light meets in one point on the detector | fields (0, 0), (3.75, 0) and (7.5, 0) | 0 | mm | 0.03 | printed | places of the slit and of the detector in table II |

## Printed but not compared

- Table III of the patent, another spectrometer with two channels, is not a lens here, see
  source.md.

## Notes

- Aperture: the patent does not print the size of the opening. It lies on one side of the axis, so
  that the light can go back on the other side. A beam 200 mm wide with its middle at y = 150 on
  the stop fits.
- Field: 15 degrees is printed.
- The number d_2 of the last corrector mirror (surface 48) is printed 3.862525E-01, which cannot
  be. It is read as 3.862525E-12, the power of the first corrector. With it the light meets within
  15 um, with other powers it does not come closer than 0.1 mm.
- The shape of the last corrector is used with all signs turned (radius, d_2 and d_3). The picture
  is sharp only this way. With the printed signs the blur is more than 1 mm.
- The radii of the two corrector mirrors are printed with E-07 and E-06 and read as -0.274969E07
  and -0.249911E06 mm (before the signs were turned). Table III of the patent prints such radii
  with positive powers, and with them the picture is sharp.
- After the flat fold mirror the axis turns by 12 degrees. The prism and the last corrector are
  placed along this new axis.
- On the slit mirror the light meets within 2 to 4 um.
- Check: light 200 mm wide was traced for all the fields, its middle 150 mm above the middle of
  the stop. It meets on the image within 7 to 14 um (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
