# Camera lens with a bendable mirror for focusing, example 4, object at 100 mm

- lens: US7025468B2/example-4-near
- source: US7025468B2
- example: Example 4, position 3, in text.md
- type: camera lens, freeform prism
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 4.98
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus that focuses without moving any part. A thin mirror changes its
shape by electric force when the object comes nearer. The light enters a freeform prism, is thrown
back once inside, leaves to meet the bendable mirror, comes back and after one more reflection
goes to the sensor.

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
- Entrance pupil diameter 1.779.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.21), (0, -20.21), (26.14, 0), (26.14,
  20.21), (26.14, -20.21).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.06 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 1.99 | 1.5254 / 56.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -3.7147634 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0.8806033 | air | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -0.8838089 | mirror | bendable mirror, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | -5.2197873 | 1.5254 / 56.2 | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 2.2522597 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0.5428668 | air | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 0 | air | reference plane, no glass, surface 9 in the patent |
| 17 | sphere | infinity | 0.55 | 1.5163 / 64.1 | surface 10 in the patent |
| 18 | sphere | infinity | 0.5 | air | surface 11 in the patent |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.064436 | -0.0067388 | -0.012975 | -0.032086 | -0.012975 | 0.0090329 | -0.0067388 |
| x^0 y^2 | -0.073115 | 0.0035615 | -0.030719 | -0.035736 | -0.030719 | -0.010012 | 0.0035615 |
| x^2 y^1 |  | 1.070500E-04 | 5.098000E-05 | 1.624200E-04 | 5.098000E-05 | 7.122000E-04 | 1.070500E-04 |
| x^0 y^3 |  | -1.420400E-04 | 4.382100E-04 | -2.274200E-04 | 4.382100E-04 | -1.000900E-04 | -1.420400E-04 |
| x^4 y^0 | -2.763300E-04 | 7.153200E-05 | 7.690900E-05 | -9.297100E-05 | 7.690900E-05 | 4.520900E-05 | 7.153200E-05 |
| x^2 y^2 | -0.0012071 | 1.557100E-06 | 2.624400E-04 | -2.156900E-04 | 2.624400E-04 | 8.806500E-05 | 1.557100E-06 |
| x^0 y^4 | -0.0023377 | -2.531700E-05 | -1.294200E-04 | -8.823400E-05 | -1.294200E-04 | 8.594200E-06 | -2.531700E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -60.85 | 0 | 0 | decenter first |
| 5 | 0 | -6.6633875 | 104.23 | 0 | 0 | decenter first |
| 7 | 0 | -0.3785999 | 0.49 | 0 | 0 | decenter first |
| 9 | 0 | 0.3710551 | -0.49 | 0 | 0 | decenter first |
| 11 | 0 | -1.9745432 | -58.79 | 0 | 0 | decenter first |
| 13 | 0 | 3.881047 | -45.44 | 0 | 0 | decenter first |
| 15 | 0 | -1.1170477 | 0.21 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the sensor for all fields with a pupil of 1.78 mm. They meet within
  0.010 to 0.064 mm (rms diameter). The middle ray meets the sensor 0.002 mm from its middle. That
  proves places and shapes.
- Focal length: printed 4.98 mm. A ray close to the middle ray gives 5.63 mm in x and 5.39 mm in
  y. The patent does not say how its number is meant, so it is not used as an expected value.
- Printed F-number: 2.8. The pupil is the printed focal length divided by it. The sensor has 4.88
  x 3.67 mm.
- The patent prints three positions: far away, 1000 mm and 100 mm. Only the shape of the bendable
  mirror changes between them. This one is for 100 mm.
- The printed text lacks the last two rows of places in the table for 100 mm. They are the same as
  in the table for far objects, as in all other examples.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
