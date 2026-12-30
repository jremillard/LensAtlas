# Wide-angle camera for a satellite, two mirrors, 60 degrees

- lens: US4497540A/table-1
- source: US4497540A
- example: table I
- type: mirror telescope
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors only
- configurations: 1
- object: infinity
- half_field_deg: 30.0
- wavelength_um: 0.55
- reading: AI

## Description

The camera of a satellite that looks at a strip of the Earth. It has a nearly flat mirror with a
slight aspheric shape and a large sphere behind it, like a Schmidt telescope without glass. The
first mirror stands at the center of the sphere, so every direction is pictured alike. The image
is a line on a sphere. By NASA, from the patent "Optical system".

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
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: not given in the text. Use an entrance pupil of 500 mm for drawings.
- Fields, field angle in deg as (x, y): (0, 0), (10, 0), (20, 0), (30, 0).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 6, sphere with the radius 1196.88.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | plane across the light that comes in |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | -570809 | -2381.0833298 | mirror | stop |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | 2389.947 | 1188.487 | mirror | surface 26 in the patent |
| 6 | sphere | 1196.881 |  |  | surface 28 in the patent, image |

| term | surface 3 |
|---|---|
| K | 0 |
| x^4 y^0 | -3.165373E-12 |
| x^2 y^2 | -5.506610E-12 |
| x^0 y^4 | -2.394880E-12 |
| x^6 y^0 | 2.973367E-16 |
| x^4 y^2 | 8.808028E-16 |
| x^2 y^4 | 8.697363E-16 |
| x^0 y^6 | 2.862696E-16 |
| x^8 y^0 | -3.350597E-21 |
| x^6 y^2 | -1.360088E-20 |
| x^4 y^4 | -2.070348E-20 |
| x^2 y^6 | -1.400674E-20 |
| x^0 y^8 | -3.553547E-21 |
| x^10 y^0 | 1.550456E-26 |
| x^8 y^2 | 7.716960E-26 |
| x^6 y^4 | 1.536360E-25 |
| x^4 y^6 | 1.529360E-25 |
| x^2 y^8 | 7.611961E-26 |
| x^0 y^10 | 1.515456E-26 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -3 | 0 | 0 | decenter first |
| 4 | 0 | -124.7872896 | -3 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| w | full width of the picture along the curved image, twice the image radius times the angle of its edge | field (30, 0) | 1000 | mm | 329 | printed | text: "approximately 50 microns high and 1 meter wide" |

## Printed but not compared

- Nothing else is printed for this lens.

## Notes

- Aperture: the patent does not print the size of the opening. It says only that it has the shape
  of a segment of a circle at the edge of the first mirror. The shape of the mirror is balanced
  for light 500 mm wide (F/2.4).
- Field: 60 degrees is printed. The picture is a line along x.
- The number d_10 is printed 1.004577E-10. The other three numbers of this kind are close to 1,
  and with 1.004577 the light meets within 0.12 mm instead of 0.9 mm. So E-00 is used.
- Check: light 500 mm wide was traced for all the fields. It meets on the image within 106 to 188
  um (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
