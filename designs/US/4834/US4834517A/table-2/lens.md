# Telescope of three mirrors without obscuration, F/4, 10 degrees wide

- lens: US4834517A/table-2
- source: US4834517A
- example: second preferred embodiment, table 2
- type: mirror telescope
- elements: 3
- surfaces: sphere, conic, mirror, tilted and decentered
- materials: mirrors only
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 5.6
- wavelength_um: 0.55
- reading: AI

## Description

A telescope of three mirrors that looks at a long narrow strip of the scene, for sensors that
sweep over the ground. The first mirror makes a picture between it and the second mirror, where a
field stop can keep out stray light. The pupil lies in front of the telescope and beside the axis,
so nothing stands in the way of the light. Its field is 1 by 10 degrees. The second and third
mirrors are spheres, which are cheaper to make and to test. By Hughes Aircraft.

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
- Entrance pupil diameter 0.25.
- Fields, field angle in deg as (x, y): (0, 2), (0, 1.5), (0, 2.5), (5, 2), (5, 1.5), (5, 2.5).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.241 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | conic | -2.276 | -1.338 | mirror | first mirror, surface 2 in the patent |
| 4 | sphere | -0.728 | 0.689 | mirror | second mirror, surface 3 in the patent |
| 5 | sphere | -0.943 | -1.114 | mirror | third mirror, surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity |  |  | image |

| surface | K | A4 |
|---|---|---|
| 3 | -0.8199 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.3 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 0 | -0.132 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | full aperture, across the plane of the drawing | 1 | mm | 0.02 | printed | text, table 2 |

## Printed but not compared

- F-number: the printed one is the focal length divided by the pupil diameter. The beam is tilted
  at the picture, so its cone differs a little.
- Pupil magnification: printed, not compared.

## Notes

- The patent prints this telescope scaled to a focal length of 1. The unit is called mm here.
- The pupil lies 0.3 mm above the axis of the first mirror, so that no mirror stands in the light
  of another one.
- A decenter and tilt of the table moves only the mirror itself. The thicknesses go on along the
  axis of the first mirror. Only read like this is the picture sharp in all three tables of the
  patent. A counterclockwise tilt turns the z axis towards +y.
- Check: the full beam meets within 0.20 to 0.23 um (rms diameter) over the field, for a focal
  length of 1 mm.
- The patent does not say on which side of the axis the field lies ("an offset of 2 degrees").
  Light that goes upwards is used here, the picture is a little sharper on this side.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
