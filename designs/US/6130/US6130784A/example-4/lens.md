# Eyepiece of a head-worn display, one freeform prism, 52 mm

- lens: US6130784A/example-4
- source: US6130784A
- example: Numerical example 4 in text.md
- type: eyepiece, freeform prism
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.8
- half_field_deg: 15 in x, 11.4 in y
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece for one eye of a head-worn display by Olympus: a prism with three freeform faces. A
glass block between it and the displays brings the light of two displays together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Tilts and shifts: a coordinate break first moves the axes, then turns them about x. The numbers
  are worked out from the places and angles of the patent, which are measured from the middle of the
  pupil. An angle of the patent counts the other way.
- XY terms: they are added to the surface height z, with x and y in mm.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (15, 0), (0, 11.4), (0, -11.4), (15, 11.4).
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 26.44 | air | stop, pupil of the eye |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 11.0892277 | 1.4924 / 81.8 | FFS1, light goes in |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 33.4308223 | mirror | FFS2, reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 13.2624198 | mirror | FFS1, reflection |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.9613859 | air | FFS3, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 25 | 1.5163 / 64.1 | coupling block, glass assumed |
| 12 | sphere | infinity | 5 | air | coupling block, back face |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^2 | -4.1181E-05 | 0.0034703 | -4.1181E-05 | 1.6275E-04 |
| x^0 y^3 | -9.9897E-07 | -3.4265E-06 | -9.9897E-07 |  |
| x^0 y^4 | -6.3209E-08 | -4.4017E-08 | -6.3209E-08 | -5.2872E-06 |
| x^0 y^5 | 5.3781E-10 | -1.1085E-08 | 5.3781E-10 |  |
| x^2 y^0 | -8.4183E-04 | 0.0044191 | -8.4183E-04 | -6.7464E-04 |
| x^2 y^1 | -2.8884E-05 | 4.8862E-07 | -2.8884E-05 | -2.0079E-05 |
| x^2 y^2 | -1.8957E-07 | -6.7498E-07 | -1.8957E-07 | -1.6214E-06 |
| x^2 y^3 | 1.0228E-08 | 1.0044E-09 | 1.0228E-08 |  |
| x^4 y^0 | 2.2529E-06 | 1.5056E-07 | 2.2529E-06 | -4.4927E-06 |
| x^4 y^1 | -7.3574E-08 | -6.0956E-08 | -7.3574E-08 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -40.93 | 10.96 | 0 | 0 | decenter first |
| 4 | 0 | 50.193852 | 151.89 | 0 | 0 | decenter first |
| 6 | 0 | 39.048354 | -151.89 | 0 | 0 | decenter first |
| 8 | 0 | 22.929734 | 55.24 | 0 | 0 | decenter first |
| 10 | 0 | -1.5254107 | -21.2 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| chief_y | height y of the central ray on the picture plane | central ray of the pupil, field 0 | 0 | mm | 0.06 | printed | the table puts the middle of the picture there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- FFS3: the patent prints C_16 (x⁴) as -4.4927E-05. It is taken as -4.4927E-06: the beams at the end
  of the field in x are then ten times sharper (0.05 instead of 0.8), and the picture keeps its
  scale.
- The table names no glass for the block of 25 mm between the prism and the display. With an index
  of 1.5163 (Abbe number 64.1, BK7) the picture is sharp on the display within 0.004; as air it is
  0.18 wide. So this glass is used.
- The table is given from the eye to the display. The real light goes the other way. The central ray
  lands 0.052 from the middle of the picture. The rms size of the beams is at most 0.053 over the
  field.
- The table was read by an AI from the text of the patent and traced before it was taken.
