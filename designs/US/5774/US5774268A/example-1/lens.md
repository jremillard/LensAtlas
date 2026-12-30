# Eyepiece for a head-worn display with a prism and two reflections, 25.5 mm

- lens: US5774268A/example-1
- source: US5774268A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 25.5
- half_field_deg: 33.4
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One glass block with a semitransparent film at 45
degrees and a concave mirror on its side. The table runs backwards, from the eye to the display.
By Olympus, from the patent "Head- or face-mounted image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives distances along the axis and the angle of each surface to it. After a mirror
  the signs of distances and radii turn around. The shifts, tilts and distances here were
  calculated from these numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 17.45), (0, -17.45), (30.1, 0), (30.1, 17.45),
  (30.1, -17.45).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23 | air | stop, surface 1 in the patent |
| 2 | sphere | infinity | 11.25 | 1.5254 / 56.26 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | -9.0156115 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | -77.2112 | -23.75 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | even asphere | 681.3345 | 8.46 | air | surface 5 in the patent |
| 9 | sphere | infinity | 1.02 | 1.51633 / 64.15 | surface 6 in the patent |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 4.764700E-05 | -9.986200E-08 | 9.700000E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 5 | 0 | -9.0156115 | 135 | 0 | 0 | decenter first |
| 7 | 0 | 0 | -180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The rays at the edge of the printed field, 60.2 x 34.9 degrees, meet the display 14.97 mm to the
  side and 8.4 mm up. The printed display is 29.9 x 16.8 mm.
- The semitransparent film at 45 degrees is a mirror in this table. The light passes it once more
  on its way to surface 5, which changes nothing.
- The last plate stands against the display, so the focal length is given for air: 38.67 mm /
  1.51633.
- The patent does not print the distance of the picture. With a picture 1 m in front of the eye
  the light spots are smaller than with parallel light (0.001 instead of 0.07 mm in the middle),
  so 1 m is used.
- The distance of the object is negative: the user sees a virtual picture 1 m in front of the eye.
  The light traced backwards from the eye runs together towards it, so the object point lies
  behind surface 1.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.001 to
  0.401 mm (rms diameter).
- Focal length: the patent prints none for this example. 25.50 mm was traced with a ray close to
  the axial ray (in y it is 25.50 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
