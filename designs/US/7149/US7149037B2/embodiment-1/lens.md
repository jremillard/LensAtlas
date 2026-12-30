# Zoom lens with four sliding free-form plates, 5 to 20 mm

- lens: US7149037B2/embodiment-1
- source: US7149037B2
- example: First embodiment, tables 4 to 6
- type: zoom lens
- elements: 4
- surfaces: sphere, freeform XY polynomial, decentered
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon without any lens that moves along the axis, from the patent "Zoom lens system".
A pair of thin plates with wavy faces works like one lens whose power depends on how far the plates
are slid apart, up and down across the axis (the principle of Alvarez). The front pair changes from
a converging to a diverging lens and the rear pair the other way round. So the focal length goes
from 20 to 5 mm while all four plates stay in their planes and the image stays in place. All glass
is only 5 mm long.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- XY polynomial: z is the sum of the coefficients times x^m y^n. The patent calls them C(mn), with m
  for x and n for y; C2 is C(02).
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter 0.8.
- Fields, field angle in deg as (x, y): (0, 0), (18.6, 0), (0, 14.3), (18.6, 14.3), (18.6, -14.3).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 18, plane.

| position | y1 | y10 |
|---|---|---|
| 1 | 1.06214 | -1.70461 |
| 2 | 0.68122 | -0.1551 |
| 3 | -0.13833 | 1.42971 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | infinity | 0.7 | 1.527277 / 66.4918 | lens E1 |
| 3 | XY polynomial | infinity | 0 | air |  |
| 4 | coordinate break |  | 0.4 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0.7 | 1.519354 / 67.1899 | lens E2 |
| 7 | sphere | infinity | 0 | air |  |
| 8 | coordinate break |  | 1.4 |  |  |
| 9 | sphere | infinity | 2.3 | air | stop |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.7 | 1.566904 / 63.4698 | lens E3 |
| 12 | XY polynomial | infinity | 0 | air |  |
| 13 | coordinate break |  | 0.5 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0.9 | 1.573768 / 63.0139 | lens E4 |
| 16 | sphere | infinity | 0 | air |  |
| 17 | coordinate break |  | 4.4 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 12 | surface 15 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^2 | -8.56E-03 | 3.94E-03 | 1.68E-03 | 6.94E-04 |
| x^2 y^0 | -2.11E-02 | -3.26E-02 | -2.07E-01 | -2.26E-01 |
| x^0 y^3 | 1.89E-02 | 2.46E-02 | 1.90E-02 | 1.78E-02 |
| x^2 y^1 | 6.78E-02 | 7.77E-02 | 5.25E-02 | 6.53E-02 |
| x^0 y^4 | 2.79E-04 | -1.25E-04 | -1.35E-04 | -5.86E-04 |
| x^2 y^2 | 4.80E-03 | 3.57E-03 | 4.90E-03 | -6.94E-03 |
| x^4 y^0 | 1.44E-02 | 1.93E-02 | 2.84E-02 | 3.54E-02 |
| x^0 y^5 | -8.42E-04 | 5.76E-05 | 5.96E-04 | 5.08E-04 |
| x^2 y^3 | -2.64E-03 | -7.63E-03 | 3.91E-03 | 3.83E-03 |
| x^4 y^1 | -2.98E-03 | -2.02E-03 | 7.73E-03 | -3.88E-03 |
| x^0 y^6 | -1.94E-04 | -1.94E-04 | 1.57E-04 | -8.62E-05 |
| x^2 y^4 | -5.55E-04 | 2.73E-03 | 8.18E-04 | -1.05E-03 |
| x^4 y^2 | -3.14E-04 | -3.45E-04 | 1.62E-03 | 7.78E-04 |
| x^6 y^0 | -5.15E-03 | -9.78E-03 | -1.37E-03 | -3.05E-03 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | y1 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -y1 | 0 | 0 | 0 | decenter first |
| 5 | 0 | -y1 | 0 | 0 | 0 | decenter first |
| 8 | 0 | y1 | 0 | 0 | 0 | decenter first |
| 10 | 0 | y10 | 0 | 0 | 0 | decenter first |
| 13 | 0 | -y10 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -y10 | 0 | 0 | 0 | decenter first |
| 17 | 0 | y10 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length in x | position 1 | 20 | mm | 1.0 | printed | text: focal length from 5 mm to 20 mm |
| f3 | focal length in x | position 3 | 5 | mm | 0.4 | printed | text: focal length from 5 mm to 20 mm |

## Printed but not compared

- Lateral aberrations and distortion grids: only as curves in figures.

## Notes

- Corrected: C21 of the first face of lens E2 is 7.77E-02. The patent prints 7.77E-04. For such a
  pair C21 must be about three times C3 on every face, as it is on the other three. With the printed
  number the light on the axis meets only within 0.31 mm; with the corrected one within 0.009 mm. No
  other change of one digit, sign or power of ten does as well.
- Table 6 calls the four free faces S3, S4, S8 and S9; table 4 counts from another start and calls
  them s2, s3, s7 and s8. The order is the same.
- The text gives round focal lengths, 5 and 20 mm.
- Rays traced through a pupil of 0.8 mm: the focal lengths are 19.41, 10.91 and 5.33 mm in x and
  18.78, 10.84 and 5.27 mm in y. The light from a far point on the axis meets within 9.2, 5.3 and
  7.9 um (rms radius). The figures of the patent have a scale of 20 um.
- The numbers were read by an AI from the text of the patent and traced before they were taken.
