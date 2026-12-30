# Eyepiece of a head-worn display, freeform prisms, right eye, 25 mm

- lens: US6795042B1/example-28
- source: US6795042B1
- example: Example 28 in text.md
- type: eyepiece, freeform prisms
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25.2 in x, 25.6 in y
- half_field_deg: 10 in x, 7.5 in y
- wavelength_um: 0.5876
- reading: AI

## Description

Optics of a head-worn display by Olympus. One small display in the middle serves both eyes without a
half mirror. The file has the path for the right eye; the left one is its mirror image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Tilts and shifts: a coordinate break first moves the axes, then turns them about x. The numbers
  are worked out from the places and angles of the patent, which are measured from the middle of the
  pupil. An angle of the patent counts the other way.
- XY terms: they are added to the surface height z, with x and y in mm.

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (10, 0), (0, 7.5), (0, -7.5), (10, 7.5).
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 30 | air | stop, pupil of the eye |
| 2 | XY polynomial | infinity | 36.05 | 1.5254 / 56.2 | FFS1, light goes in |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -34.1805637 | mirror | FFS2, reflection |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 41.5939299 | mirror | FFS3, reflection |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0.9735456 | air | FFS4, light goes out |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 21.5893519 | 1.5254 / 56.2 | FFS5, light goes in |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -24.3491436 | mirror | FFS6, reflection |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 25.4831335 | mirror | FFS7, reflection |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 4.99 | air | FFS8, light goes out |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 | surface 16 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^2 | -0.0085943 | -0.0034151 | 0.0020899 | 0.0046863 | 0.0078112 | -0.0026792 | 0.010913 | -0.016909 |
| x^0 y^3 |  | 5.9643E-06 | 1.2427E-05 |  |  |  |  |  |
| x^2 y^0 | -0.008404 | -0.0048109 | 8.5504E-04 | -0.0041338 | 0.018948 | -0.0029136 | 0.010066 | -0.022044 |
| x^2 y^1 |  | 7.6983E-06 | 3.971E-06 |  |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.73 | -18.69 | 0 | 0 | decenter first |
| 5 | 0 | -15.44119 | -28.27 | 0 | 0 | decenter first |
| 7 | 0 | 11.955797 | -23.89 | 0 | 0 | decenter first |
| 9 | 0 | -0.2123887 | -1.33 | 0 | 0 | decenter first |
| 11 | 0 | -3.3119607 | 25.8 | 0 | 0 | decenter first |
| 13 | 0 | 7.4899402 | 28.93 | 0 | 0 | decenter first |
| 15 | 0 | -4.4673039 | 17.45 | 0 | 0 | decenter first |
| 17 | 0 | -0.02 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| path | optical path of the central ray from the display to the eye prism | central ray of the pupil, field 0; length times index | 117.5 | mm | 0.1 | printed | SUMD_1 of condition (6) in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.05 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture 1 m in front of it. Traced from the eye, the light
  runs towards a point 1000 behind surface 1, so the object distance is negative.
- The central ray lands 0.008 from the middle of the display. The optical path from the display to
  the eye prism is 117.5, printed 117.5. A field of 10 degrees in x lands 4.40 from the middle in x,
  and one of 7.5 degrees in y 3.35 in y; half the printed size of the display is 4.45 and 3.35.
- The beams of the pupil have an rms size of 0.006 in the middle of the display and at most 0.011 at
  the ends of the axes and in one corner.
- The surface table names the last face FFS9. The list of the coefficients has FFS8 and no FFS9, so
  FFS8 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
