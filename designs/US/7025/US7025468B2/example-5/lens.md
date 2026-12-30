# Camera lens with a bendable mirror for focusing, example 5, object far away

- lens: US7025468B2/example-5
- source: US7025468B2
- example: Example 5, position 1, in text.md
- type: camera lens, freeform prism
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 7.75
- f_number: 2.8
- half_field_deg: 17.8
- wavelength_um: 0.58756
- reading: AI

## Description

A small camera lens by Olympus that focuses without moving any part. A thin mirror changes its
shape by electric force when the object comes nearer. The light goes through a freeform prism to
the bendable mirror behind it, back into the prism, and after three more reflections inside to the
sensor.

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

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.768.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.92), (0, -10.92), (14.43, 0), (14.43,
  10.92), (14.43, -10.92).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.14 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 1.7668026 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0.655507 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -0.6185999 | mirror | bendable mirror, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -3.0931063 | 1.5254 / 56.2 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 3.9299012 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -2.0366478 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 3.4141147 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 1.0224776 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 0 | air | reference plane, no glass, surface 10 in the patent |
| 20 | sphere | infinity | 0.55 | 1.5163 / 64.1 | surface 11 in the patent |
| 21 | sphere | infinity | 0.5 | air | surface 12 in the patent |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.018163 | -0.0045005 | 0.0039639 | -0.0045005 | 0.018163 | 0.043696 | 0.044714 | 0.043696 |
| x^0 y^2 | 0.011651 | 9.013800E-04 | -0.0021776 | 9.013800E-04 | 0.011651 | 0.01043 | 0.025659 | 0.01043 |
| x^2 y^1 | 0.0030002 | 0.0045271 | 0.0021463 | 0.0045271 | 0.0030002 | 0.0071557 | 0.001953 | 0.0071557 |
| x^0 y^3 | -3.538300E-04 | -0.0015303 | 0.0015585 | -0.0015303 | -3.538300E-04 | -0.0012829 | -0.0021893 | -0.0012829 |
| x^4 y^0 | -3.312200E-04 | 3.344600E-04 | -4.781700E-04 | 3.344600E-04 | -3.312200E-04 | -9.549400E-05 | 1.965000E-04 | -9.549400E-05 |
| x^2 y^2 | 1.271600E-04 | 5.968000E-04 | 1.310600E-04 | 5.968000E-04 | 1.271600E-04 | 4.073000E-05 | -9.002500E-05 | 4.073000E-05 |
| x^0 y^4 | 9.726800E-06 | 2.304900E-04 | -1.017400E-04 | 2.304900E-04 | 9.726800E-06 | 6.526200E-05 | 2.276200E-04 | 6.526200E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -3.33 | 9.55 | 0 | 0 | decenter first |
| 4 | 0 | 3.542218 | -24.88 | 0 | 0 | decenter first |
| 6 | 0 | -0.407812 | -4.86 | 0 | 0 | decenter first |
| 8 | 0 | 0.4618812 | 4.86 | 0 | 0 | decenter first |
| 10 | 0 | -2.4701403 | 24.88 | 0 | 0 | decenter first |
| 12 | 0 | -4.7944423 | -6.1 | 0 | 0 | decenter first |
| 14 | 0 | -3.1081933 | -33.51 | 0 | 0 | decenter first |
| 16 | 0 | 1.4671813 | 33.51 | 0 | 0 | decenter first |
| 18 | 0 | -2.5030061 | -13.05 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the sensor for all fields with a pupil of 2.77 mm. They meet within
  0.006 to 0.024 mm (rms diameter). The middle ray meets the sensor 0.004 mm from its middle. That
  proves places and shapes.
- Focal length: printed 7.75 mm. A ray close to the middle ray gives 8.36 mm in x and 8.11 mm in
  y. The patent does not say how its number is meant, so it is not used as an expected value.
- Printed F-number: 2.8. The pupil is the printed focal length divided by it. The sensor has 4.88
  x 3.67 mm.
- The patent prints three positions: far away, 1000 mm and 100 mm. Only the shape of the bendable
  mirror changes between them. This one is for an object far away.
- The printed text lacks the first half of this table. Prism and places are the same at all
  distances and were taken from the table for 1000 mm; the mirror shape is printed.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
