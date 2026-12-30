# Eyepiece of an electronic camera, one freeform prism, 18 mm

- lens: US6633337B1/example-8
- source: US6633337B1
- example: Example 8 in text.md
- type: eyepiece, freeform prism
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 18.929 in x, 17.612 in y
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
| 1 | sphere | infinity | 20.124 | air | stop, pupil of the eye |
| 2 | XY polynomial | infinity | 10.59 | 1.4922 / 57.5 | first face |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -6.9748393 | mirror | second face, reflection |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 9.7742016 | mirror | third face, mirror |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 9.0550892 | air | second face, light goes out |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^2 | 0.022153 | 0.0020409 | 0.0099446 | 0.0020409 |
| x^0 y^3 |  | -1.8605E-05 | -7.0627E-05 | -1.8605E-05 |
| x^2 y^0 | 0.028411 | 0.0066975 | 0.011558 | 0.0066975 |
| x^2 y^1 |  | -7.9159E-05 | -1.1373E-04 | -7.9159E-05 |
| x^2 y^2 | -3.1319E-05 | -7.5458E-06 | -4.6407E-06 | -7.5458E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -47.72 | 0 | 0 | decenter first |
| 5 | 0 | -7.6707853 | -28.24 | 0 | 0 | decenter first |
| 7 | 0 | 3.4575011 | 28.24 | 0 | 0 | decenter first |
| 9 | 0 | -4.6280677 | -4.59 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length in x | parallel ray 1 mm beside the central ray | 18.929 | mm | 0.25 | printed | example 8 in text.md |
| fy | focal length in y | parallel ray 1 mm beside the central ray | 17.612 | mm | 0.25 | printed | example 8 in text.md |
| chief_y | height y of the central ray on the display | central ray of the pupil, field 0 | 0 | mm | 0.005 | printed | the table puts the middle of the display there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. The eye sees the picture far away. Traced from the eye, the light runs towards
  a point 2000 behind surface 1, so the object distance is negative.
- The focal lengths 19.13 in x and 17.83 in y are calculated from a ray 1 mm beside the central ray
  and its angle behind the prism. The patent prints 18.929 and 17.612, about 1 % less. The chief ray
  lands within 0.004 of the middle of the display, and the beams from the pupil are sharp there
  within 0.05.
- The faces have no other terms than those listed. The terms C_8 and C_10 of the patent are y³ and
  x² y.
- The table was read by an AI from the text of the patent and traced before it was taken.
