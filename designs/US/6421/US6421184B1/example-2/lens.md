# Eyepiece for both eyes from one display, solid prism bent in three dimensions, field 30 degrees, example 2

- lens: US6421184B1/example-2
- source: US6421184B1
- example: Example 2, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- half_field_deg: 18.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus. One small display serves both eyes: its
light enters a prism that splits it into two paths, one to each eye. This table is the path of one
eye. The light is reflected five times in one solid piece of plastic, on curved free-form faces
that also turn it sideways, and makes an intermediate image inside. The table runs from the eye to
the display.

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
- The patent gives for each surface its shift X, Y, Z and three tilts from the pupil. The shifts,
  tilts and distances here were calculated from these numbers. A positive printed tilt about x
  turns the z axis towards +y.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.3), (0, -11.3), (15, 0), (15, 11.3), (15,
  -11.3), (-15, 0), (-15, 11.3), (-15, -11.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.28 | air | stop, pupil of the eye, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -83.2 | 7.8723675 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.0767995 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -83.2 | 12.8125116 | mirror | mirror inside the prism, total reflection at the face beside the eye, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 8.8176288 | 1.5254 / 56.2 | place of the intermediate image, inside the glass, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -33.2983676 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -18.1945982 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -29.3789515 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | even asphere | -16.07 | 2.0050324 | air | light passes out beside the display, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 2.757200E-06 | -8.059000E-10 |
| 7 | 0 | 2.757200E-06 | -8.059000E-10 |
| 17 | 0 | 1.013500E-04 | 0 |

| term | surface 5 | surface 11 | surface 13 | surface 15 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0094211 | -2.326500E-04 | -0.0044861 | -0.0069833 |
| x^1 y^1 |  | 0.0025719 | -0.001358 | -1.373600E-04 |
| x^0 y^2 | -0.010652 | -0.0056313 | -0.0045982 | -0.0074147 |
| x^3 y^0 |  | -6.971100E-05 | -5.087800E-05 | 2.597700E-05 |
| x^2 y^1 | 4.956300E-06 | -4.690900E-04 | 2.659200E-05 | -5.536200E-07 |
| x^1 y^2 |  | 6.877300E-05 | -3.747400E-05 | 1.094800E-05 |
| x^0 y^3 | 4.287300E-05 | -2.541200E-04 | 1.202600E-05 | -1.271600E-05 |
| x^4 y^0 | -3.514300E-08 | -7.976600E-07 | 3.395700E-07 | 4.438400E-09 |
| x^3 y^1 |  | -1.216100E-05 | 6.536300E-08 | 8.226900E-07 |
| x^2 y^2 | 3.587400E-07 | 4.165800E-06 | -5.080500E-07 | 9.968900E-07 |
| x^1 y^3 |  | -8.872700E-06 | 2.792400E-07 | 1.721900E-06 |
| x^0 y^4 | -7.161700E-07 | 2.240000E-05 | 1.922400E-07 | 6.695000E-07 |
| x^5 y^0 |  | 1.673300E-06 | 4.764600E-08 | -3.672800E-08 |
| x^4 y^1 | -1.976200E-08 | 5.609800E-06 | 5.719800E-08 | -6.359400E-08 |
| x^3 y^2 |  | 6.288600E-06 | 8.578600E-09 | 1.546200E-08 |
| x^2 y^3 | -3.506800E-08 | 6.512900E-06 | 6.026700E-11 | -1.154200E-07 |
| x^1 y^4 |  | 2.695700E-06 | 3.621300E-08 | -3.859600E-08 |
| x^0 y^5 | -5.690800E-08 | 1.269700E-06 | 2.439600E-08 | -8.473300E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.36 | -20.75 | 0 | 0 | decenter first |
| 4 | 0 | -9.9869079 | 33.5 | 0 | 0 | decenter first |
| 6 | 0 | 3.9828902 | -33.5 | 0 | 0 | decenter first |
| 8 | 0 | 16.2336332 | -51.73 | 0 | 0 | decenter first |
| 10 | 0 | 0.0046638 | 13.97 | -41.34 | 62.89 | decenter first |
| 12 | 23.1721976 | -21.0640208 | 118.4926463 | 46.0969928 | 128.7819139 | decenter first |
| 14 | -4.2819263 | 8.4503848 | -138.2935203 | -27.7021065 | -87.7073069 | decenter first |
| 16 | -8.5238168 | 9.0422207 | -176.8628647 | -18.1519619 | 9.1366362 | decenter first |
| 18 | 0 | -0.0067194 | 0 | 0 | 29.24 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the display and the ray through the middle of the pupil | field (0, 0) | 0 | mm | 0.05 | printed | place of the display in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the display with a round pupil of 4 mm. They meet within 0.082 to
  0.109 mm (rms diameter), and the ray through the middle of the pupil meets the middle of the
  display to 0.01 mm. The picture stands upright on the display.
- The focal length is not printed. Near the middle ray the table gives 18.6 mm across (x) and 16.1
  mm in height (y).
- The printed pupil is a rectangle, 12 mm wide and 4 mm high, so that eyes at different distances
  from each other see the picture without an adjustment.
- Field across: 15 degrees to each side as printed; the edge comes to 4.5 mm, half of the printed
  8.9 mm of the display. Field in height: the text prints 26.6 degrees in full, but this would
  need a display of 7.9 mm. The printed 6.7 mm belong to 22.6 degrees, which are used here; the
  26.6 is probably a misprint.
- Misprint corrected: the table marks patent surface 9 (ASS2) as reflecting. It is the exit face
  of the prism: no glass is printed behind it, the text says so, and the display stands 2 mm
  behind it on its far side.
- The patent prints this same table for examples 1 and 2. It belongs to example 2: its prism
  beside the eye has three faces and is cemented to the splitting prism. Example 1 has eyepieces
  of two ordinary lenses, whose numbers are not in the text.
- This is the path of one eye. The other one follows from half a turn about the line through the
  middle of the display at a right angle to it. Both share the face beside the display.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
