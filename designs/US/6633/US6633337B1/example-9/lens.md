# Eyepiece of an electronic camera, one freeform prism, 18 mm

- lens: US6633337B1/example-9
- source: US6633337B1
- example: Example 9 in text.md
- type: eyepiece, freeform prism
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 18.282 in x, 17.973 in y
- half_field_deg: 17.5 in x, 13.3 in y
- wavelength_um: 0.5876
- reading: AI

## Description

The electronic viewfinder of a small camera by Olympus. One plastic prism with three freeform faces
enlarges a small display for the eye. The light is reflected twice inside the prism, and one face
both reflects it and lets it through.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Tilts and shifts: a coordinate break first moves the axes, then turns them about x. The numbers
  are worked out from the places and angles of the patent, which are measured from the middle of the
  pupil. An angle of the patent counts the other way.
- XY terms: they are added to the surface height z, with x and y in mm.

## System

- Object at a distance of -2000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10), (0, -10), (15, 0), (17.5, 13.3).
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 19.284 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 6.6854363 | 1.4922 / 57.5 | front face |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -9.6120055 | mirror | back mirror |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 345.8211991 | mirror | front face, total reflection |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 32.5102427 | air | third face, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^2 | 1.8566E-04 | -0.0078289 | 1.8566E-04 | -1.9292E-04 |
| x^0 y^3 | -9.3755E-06 | -1.4839E-05 | -9.3755E-06 | 1.2657E-06 |
| x^2 y^0 | -0.005996 | -0.011744 | -0.005996 | -0.18773 |
| x^2 y^1 | -1.2098E-04 | 1.234E-05 | -1.2098E-04 | 4.7538E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.23 | -8.28 | 0 | 0 | decenter first |
| 4 | 0 | -7.9455989 | 27.69 | 0 | 0 | decenter first |
| 6 | 0 | 3.9289884 | -27.69 | 0 | 0 | decenter first |
| 8 | 0 | -55.256974 | -84.33 | 0 | 0 | decenter first |
| 10 | 0 | 340.63293 | 40.47 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length in x | parallel ray 1 mm beside the central ray | 18.282 | mm | 0.25 | printed | example 9 in text.md |
| fy | focal length in y | parallel ray 1 mm beside the central ray | 17.973 | mm | 0.25 | printed | example 9 in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.005 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture far away. Traced from the eye, the light runs towards
  a point 2000 behind surface 1, so the object distance is negative.
- The focal lengths 18.33 in x and 18.09 in y are calculated from a ray 1 mm beside the central ray
  and its angle behind the prism. The patent prints 18.282 and 17.973, up to 1 % less. The chief ray
  lands within 0.004 of the middle of the display, and the beams from the pupil are sharp there
  within 0.05.
- The faces have no other terms than those listed. The terms C_8 and C_10 of the patent are y³ and
  x² y.
- The table was read by an AI from the text of the patent and traced before it was taken.
