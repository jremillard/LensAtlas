# Zoom viewfinder with free-form prisms, two bending prisms

- lens: US6529330B1/embodiment-2
- source: US6529330B1
- example: embodiment 2, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder for cameras, by Canon. A front part makes a real picture, and an eyepiece shows it to
the eye. Two prisms with free-form mirrors inside fold the light, focus it and move for zooming.
Mirrors have no color error, so the parts can be cheap plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way. The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y, a positive tilt about y turns it towards +x. Its thickness
  follows the new z axis.

## System

- Object at a distance of 2000 from surface 1.
- Stop: surface 25.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 26, plane.

| position | stop diameter | half field (deg) | d10 | d20 |
|---|---|---|---|---|
| 1 | 3.4 | 19.1 | 7.08 | 6.57 |
| 2 | 3.4 | 13 | 3.06 | 13.06 |
| 3 | 3.4 | 9.8 | 1 | 19.57 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 9.974 | 8.5 | 1.49171 / 57.4 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 0 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | -6.43 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 0 | mirror | surface 3 in the patent |
| 7 | coordinate break |  | 8 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -11.829 | 0 | air | surface 4 in the patent |
| 10 | coordinate break |  | d10 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | 12 | 0 | 1.49171 / 57.4 | surface 5 in the patent |
| 13 | coordinate break |  | 8.5 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 0 | mirror | surface 6 in the patent |
| 16 | coordinate break |  | -6.42 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 19 | coordinate break |  | 8.5 |  |  |
| 20 | sphere | -9.496 | d20 | air | surface 8 in the patent |
| 21 | sphere | infinity | 1 | 1.49171 / 57.4 | surface 9 in the patent |
| 22 | sphere | infinity | 21.76 | air | surface 10 in the patent |
| 23 | asphere | 20.894 | 4.5 | 1.49171 / 57.4 | surface 11 in the patent |
| 24 | asphere | -26.217 | 30 | air | surface 12 in the patent |
| 25 | sphere | infinity | -1000 | air | surface 13 in the patent, pupil of the eye, stop |
| 26 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 23 | -2.02 | -4.4601E-05 | 3.35304E-07 |
| 24 | -5.254 | -5.72387E-05 | 3.30707E-07 |

| term | surface 3 | surface 6 | surface 15 | surface 18 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -1.34683E-02 | 2.15628E-02 | -1.556E-02 | -5.00313E-03 |
| x^0 y^2 | -9.71213E-03 | 1.03645E-02 | -1.24893E-02 | -2.45963E-03 |
| x^2 y^1 | 7.96275E-03 | 1.47793E-05 | -3.33147E-04 | -6.00706E-03 |
| x^0 y^3 | 2.63402E-04 | -4.34848E-06 | -4.84023E-05 | -2.19294E-04 |
| x^4 y^0 | -2.68116E-04 | 2.17257E-05 | 2.45722E-05 | -3.41198E-04 |
| x^2 y^2 | -2.07214E-04 | -2.94116E-04 | 1.14792E-04 | -1.64782E-05 |
| x^0 y^4 | 3.62602E-05 | -5.30109E-05 | 2.81557E-05 | -2.45086E-05 |
| x^4 y^1 | -2.10041E-04 | 3.95959E-05 | 6.24108E-06 | 1.30679E-04 |
| x^2 y^3 | -3.54582E-05 | -6.45927E-06 | -5.29207E-05 | 9.91165E-06 |
| x^0 y^5 | -1.54019E-05 | -1.80797E-05 | 1.40595E-05 | 1.70132E-05 |
| x^6 y^0 | 1.45692E-05 | 6.1199E-08 | 9.39664E-08 | 6.99616E-06 |
| x^4 y^2 | 2.27953E-05 | -1.73038E-05 | 8.96012E-07 | 2.51427E-06 |
| x^2 y^4 | 7.13032E-06 | 1.47358E-05 | 1.15255E-05 | 5.93074E-06 |
| x^0 y^6 | 1.70854E-06 | -1.24196E-06 | -3.25022E-06 | -1.76436E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 25 | 0 | 0 | tilts first |
| 5 | 0 | -7.66 | -25 | 0 | 0 | decenter first |
| 7 | 0 | 7.66 | 25 | 0 | 0 | tilts first |
| 8 | 0 | -7.66 | 0 | 0 | 0 | decenter first |
| 10 | 0 | 7.66 | 0 | 0 | 0 | tilts first |
| 11 | 0 | -7.66 | 0 | 0 | 0 | decenter first |
| 13 | 0 | 7.66 | 0 | 0 | 0 | tilts first |
| 14 | 0 | -7.66 | 25 | 0 | 0 | decenter first |
| 16 | 0 | 7.66 | -25 | 0 | 0 | tilts first |
| 17 | 0 | 0 | 25 | 0 | 0 | decenter first |
| 19 | 0 | 0 | -25 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| diopter | where rays close to the axis seem to come from, in 1/m, mean of x and y, seen from the pupil of the eye | position 1 | -1 | 1/m | 0.6 | printed | table of embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For the full pupil of the eye the blur is 0.4 to 0.8 thousandths of a radian (rms), in the middle
  and at the ends of the field in x and y, in all three positions. This tests the whole table.
- **Doubtful values:** the printed magnifications are 0.59, 0.86, 1.14, calculated 0.510, 0.751,
  0.993. The ratio is 0.86 in all three positions. The picture is sharp and at the printed distance
  of about 1 m, so the table is taken as right, and the magnifications are left out of the expected
  results.
- The patent prints the magnifications with a minus sign in all embodiments. In this one the light
  has a second picture in between, and the calculated picture is upright. So only sizes can be
  compared.
- The last surface before the image is the pupil of the eye. The picture that the eye sees is
  virtual and 1 m in front of it (-1 dpt), so the last thickness is -1000.
- The half field in the table is the one in y, which is the long side of the picture here. In x it
  is 14.5, 9.8, 7.4 degrees.
- The angles of the object are measured from the front surface of the first position. The calculated
  magnification is for small angles.
- The patent gives the places Y and Z and the tilts from the first surface in the wide position.
  Each tilted surface stands between two coordinate breaks, and the second one undoes the first. A
  thickness is the step in Z to the next surface and is negative where the light turns back.
- A positive tilt of the patent turns the z axis towards +y; the sign is reversed here. C_02 is y^2,
  C_20 is x^2, C_21 is x^2 y and so on.
- The constant k of the patent is used as K. The picture is sharper with it than with K = k - 1.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
