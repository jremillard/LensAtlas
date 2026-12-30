# Camera lens with a bendable mirror for focusing, example 1, object at 100 mm

- lens: US7025468B2/example-1-near
- source: US7025468B2
- example: Example 1, position 3, in text.md
- type: camera lens, freeform mirrors
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 7.75
- f_number: 3.9
- half_field_deg: 17.8
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus that focuses without moving any part. A thin mirror changes its
shape by electric force when the object comes nearer. The light falls on the bendable mirror, then
on a fixed freeform mirror, then on the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the stop. The
  filter and the sensor are placed from the reference plane. The shifts, tilts and distances here
  were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 1.987.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.92), (0, -10.92), (14.43, 0), (14.43,
  10.92), (14.43, -10.92).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5.51 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -6.7527879 | mirror | bendable mirror, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 1.9619159 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 0 | air | reference plane, no glass, surface 4 in the patent |
| 8 | sphere | infinity | 1 | 1.5163 / 64.1 | surface 5 in the patent |
| 9 | sphere | infinity | 0.5 | air | surface 6 in the patent |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.027454 | -0.0072454 |
| x^0 y^2 | -0.024438 | -0.0036417 |
| x^2 y^1 | -9.371100E-05 | 8.504000E-04 |
| x^0 y^3 | -3.865600E-05 | 6.104300E-04 |
| x^4 y^0 | -3.275100E-06 | -1.210300E-04 |
| x^2 y^2 | 1.495800E-04 | 1.910900E-04 |
| x^0 y^4 | -9.562000E-05 | -3.321500E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -19.22 | 0 | 0 | decenter first |
| 4 | 0 | -2.3584646 | 21.63 | 0 | 0 | decenter first |
| 6 | 0 | -1.6689776 | 41.59 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the sensor for all fields with a pupil of 1.99 mm. They meet within
  0.021 to 0.131 mm (rms diameter). The middle ray meets the sensor 0.002 mm from its middle. That
  proves places and shapes.
- Focal length: printed 7.75 mm. A ray close to the middle ray gives 10.20 mm in x and 10.15 mm in
  y. The patent does not say how its number is meant, so it is not used as an expected value.
- Printed F-number: 3.9. The pupil is the printed focal length divided by it. The sensor has 4.88
  x 3.67 mm.
- The patent prints three positions: far away, 1000 mm and 100 mm. Only the shape of the bendable
  mirror changes between them. This one is for 100 mm.
- Printed half fields 14.43 and 10.92 degrees; the rays at these angles land at 2.93 and 2.24 mm,
  a little outside the sensor.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
