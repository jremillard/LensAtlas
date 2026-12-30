# Telescope of three mirrors without obscuration, F/3, 12 degrees wide

- lens: US4834517A/table-1
- source: US4834517A
- example: first preferred embodiment, table 1
- type: mirror telescope
- elements: 3
- surfaces: sphere, conic, mirror, tilted and decentered
- materials: mirrors only
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 6.3
- wavelength_um: 0.55
- reading: AI

## Description

A telescope of three mirrors that looks at a long narrow strip of the scene, for sensors that
sweep over the ground. The first mirror makes a picture between it and the second mirror, where a
field stop can keep out stray light. The pupil lies in front of the telescope and beside the axis,
so nothing stands in the way of the light. Its field is 1 by 12 degrees. By Hughes Aircraft.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The table of the patent gives a decenter and a tilt for each mirror. The distances, shifts and
  tilts here were calculated from them; each coordinate break holds the way back from one mirror
  and the way to the next.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 0.33.
- Fields, field angle in deg as (x, y): (0, 1.4), (0, 0.9), (0, 1.9), (6, 1.4), (6, 0.9), (6,
  1.9).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.94 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | conic | -1.932 | -1.0724554 | mirror | first mirror, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | conic | -0.778 | 0.8587447 | mirror | second mirror, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | conic | -1.088 | -1.2422607 | mirror | third mirror, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity |  |  | image |

| surface | K | A4 |
|---|---|---|
| 3 | -0.6726 | 0 |
| 5 | -1.5633 | 0 |
| 7 | -0.0249 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.317 | 0.475 | 0 | 0 | decenter first |
| 4 | 0 | 0.171115 | -9.697 | 0 | 0 | decenter first |
| 6 | 0 | -0.3329257 | 11.342 | 0 | 0 | decenter first |
| 8 | 0 | -0.0700023 | 1.975 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | full aperture, across the plane of the drawing | 1 | mm | 0.02 | printed | text, table 1 |

## Printed but not compared

- F-number: the printed one is the focal length divided by the pupil diameter. The beam is tilted
  at the picture, so its cone differs a little.
- Pupil magnification: printed, not compared.

## Notes

- The patent prints this telescope scaled to a focal length of 1. The unit is called mm here.
- The pupil lies 0.352 mm above the axis of the first mirror, so that no mirror stands in the
  light of another one.
- A decenter and tilt of the table moves only the mirror itself. The thicknesses go on along the
  axis of the first mirror. Only read like this is the picture sharp in all three tables of the
  patent. A counterclockwise tilt turns the z axis towards +y.
- Check: the full beam meets within 0.23 to 0.29 um (rms diameter) over the field, for a focal
  length of 1 mm.
- The patent does not say on which side of the axis the field lies ("an offset of 1.4 degrees").
  Light that goes upwards is used here, the picture is a little sharper on this side.
- Correction: the thickness after the first mirror is printed as -1.171. Used here: -1.071. With
  the printed number the light meets only within 0.022 mm and the focal length is 1.016. All
  single digits and signs of the table were tried, and only this change makes the picture sharp;
  it also gives a focal length of 1.000.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
