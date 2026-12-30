# Camera lens made of one freeform prism, 5.4 mm, f/3.1

- lens: US6633337B1/example-14
- source: US6633337B1
- example: Example 14 in text.md
- type: camera lens, freeform prism
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.51 in x, 5.36 in y
- half_field_deg: 21.32 in x, 16.31 in y
- wavelength_um: 0.5876
- reading: AI

## Description

The taking lens of a small electronic camera by Olympus. It is a single prism with three freeform
faces. The light is reflected twice inside, and one face both reflects it and lets it through.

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
- Entrance pupil diameter 1.785.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.31), (0, -16.31), (21.32, 0), (21.32, 16.31).
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.487 | air | stop |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 3.5252178 | 1.8061 / 50.9 | first face |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -1.0559588 | mirror | second face, total reflection |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -2.3442211 | mirror | third face, mirror |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.6625376 | air | second face, light goes out |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 1 | 1.5163 / 64.1 | filter |
| 12 | sphere | infinity | 0.4 | 1.5163 / 64.1 | cover glass |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^2 | 0.0069172 | 0.029915 | -0.053125 | 0.029915 |
| x^0 y^3 | -0.0086695 | -0.0014235 | 6.4987E-04 | -0.0014235 |
| x^0 y^4 | -1.1168E-04 | 1.7627E-04 | -2.1358E-04 | 1.7627E-04 |
| x^0 y^5 |  | -2.0752E-05 | 2.096E-06 | -2.0752E-05 |
| x^0 y^6 |  | -8.5787E-06 |  | -8.5787E-06 |
| x^2 y^0 | -0.061395 | 0.018072 | -0.041643 | 0.018072 |
| x^2 y^1 | 0.0093979 | -1.3855E-04 | 3.2017E-05 | -1.3855E-04 |
| x^2 y^2 | -0.0066955 | -5.1449E-04 | -2.5418E-04 | -5.1449E-04 |
| x^2 y^3 |  | 2.2598E-04 | 3.5556E-05 | 2.2598E-04 |
| x^2 y^4 |  | -3.9807E-05 |  | -3.9807E-05 |
| x^4 y^0 | -0.0010032 | 2.9926E-05 | -1.4899E-04 | 2.9926E-05 |
| x^4 y^1 |  | 2.8425E-05 | 1.6431E-05 | 2.8425E-05 |
| x^4 y^2 |  | 4.2915E-06 |  | 4.2915E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -14.82 | 0 | 0 | decenter first |
| 4 | 0 | 0.1327236 | 57.91 | 0 | 0 | decenter first |
| 6 | 0 | 2.5135863 | -143.49 | 0 | 0 | decenter first |
| 8 | 0 | 1.3920461 | 143.49 | 0 | 0 | decenter first |
| 10 | 0 | -0.7088475 | 13.45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio | focal length in x divided by the focal length in y | parallel rays close to the central ray | 1.0267 |  | 0.001 | printed | 8.292 / 8.076 in example 14 of text.md |
| chief_y | height y of the central ray on the sensor | central ray of the pupil, field 0 | 0 | mm | 0.005 | printed | the table puts the middle of the sensor there |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints C_7 = +6.1395E-02 for the first face (x² of surface 3). It is taken as
  -6.1395E-02. As printed, the light does not come together at the sensor in x (the blur is 1.1
  wide). With the minus sign it is as sharp in x as in y, and the focal lengths in x and y have the
  printed ratio of 1.027.
- The patent prints the focal lengths 8.292 in x and 8.076 in y. The table gives 5.506 and 5.364,
  both 1.506 times smaller. The table and the entrance pupil of 1.785 seem to belong to the same
  lens at another scale. So only the ratio is compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
