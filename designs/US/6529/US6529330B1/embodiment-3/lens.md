# Zoom viewfinder with free-form prisms, a lens and a bending prism

- lens: US6529330B1/embodiment-3
- source: US6529330B1
- example: embodiment 3, in text.md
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
the eye. A prism with two free-form mirrors inside folds the light, focuses it and moves for
zooming. Mirrors have no color error, so the parts can be cheap plastic.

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
- Stop: surface 32.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 35, plane.

| position | stop diameter | half field (deg) | d2 | d18 |
|---|---|---|---|---|
| 1 | 4 | 19.1 | 7.33 | 8.02 |
| 2 | 4 | 13 | 10.04 | 4.52 |
| 3 | 4 | 9.8 | 11.49 | 1 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | asphere | 4.666 | 4.2 | 1.49171 / 57.4 | surface 1 in the patent |
| 2 | asphere | 45.106 | d2 | air | surface 2 in the patent |
| 3 | sphere | -16.624 | 7.5 | 1.5831 / 30.2 | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | -6.43 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent |
| 9 | coordinate break |  | 9.4 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | -6.43 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 0 | mirror | surface 7 in the patent |
| 15 | coordinate break |  | 8 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | -12.374 | 0 | air | surface 8 in the patent |
| 18 | coordinate break |  | d18 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 0 | 1.49171 / 57.4 | surface 9 in the patent |
| 21 | coordinate break |  | 0.5 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 0 | air | surface 10 in the patent |
| 24 | coordinate break |  | 21.83 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | sphere | 11.932 | 0 | 1.49171 / 57.4 | surface 11 in the patent |
| 27 | coordinate break |  | 1.9 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | asphere | -847.976 | 0 | air | surface 12 in the patent |
| 30 | coordinate break |  | 16 |  |  |
| 31 | coordinate break |  | 0 |  |  |
| 32 | sphere | infinity | 0 | air | surface 13 in the patent, pupil of the eye, stop |
| 33 | coordinate break |  | -1000 |  |  |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0.06 | -9.16702E-04 |
| 2 | 436.789 | 1.49246E-04 |
| 29 | -26092.725 | 7.8303E-05 |

| term | surface 5 | surface 8 | surface 11 | surface 14 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -4.0053E-02 | -1.11779E-01 | -3.63526E-02 | -8.7134E-03 |
| x^0 y^2 | -2.71006E-02 | -1.30187E-02 | -5.49833E-03 | 1.15266E-02 |
| x^2 y^1 | 1.41325E-04 | 2.14042E-02 | -5.61671E-04 | -3.84713E-04 |
| x^0 y^3 | 1.14103E-04 | 2.10699E-03 | 9.76436E-04 | 4.9223E-04 |
| x^4 y^0 | -5.48055E-05 | 8.97784E-03 | -1.16844E-04 | -3.98719E-04 |
| x^2 y^2 | -8.24239E-05 | -1.84425E-03 | -1.35661E-05 | -1.07203E-04 |
| x^0 y^4 | -2.29304E-05 | -1.9652E-04 | 1.5173E-04 | -2.09449E-05 |
| x^4 y^1 | 6.18919E-07 | -3.43701E-04 | 1.49562E-05 | 9.48568E-06 |
| x^2 y^3 | 1.03303E-06 | -2.67116E-04 | 3.06894E-05 | -7.06237E-07 |
| x^0 y^5 | -1.23884E-07 | 7.47585E-06 | -3.92806E-05 | -2.53816E-06 |
| x^6 y^0 | -3.91434E-07 | -4.1671E-03 | 5.10264E-07 | 4.68171E-06 |
| x^4 y^2 | -7.64819E-07 | -6.29668E-05 | 1.98723E-06 | 2.14123E-06 |
| x^2 y^4 | -5.75738E-07 | -1.37496E-05 | 7.71818E-06 | -6.12224E-07 |
| x^0 y^6 | -1.50155E-07 | -1.78278E-06 | -1.094E-05 | -2.16068E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 6 | 0 | 0 | 25 | 0 | 0 | tilts first |
| 7 | 0 | -7.66 | -15 | 0 | 0 | decenter first |
| 9 | 0 | 7.66 | 15 | 0 | 0 | tilts first |
| 10 | 0 | -11.08 | -15 | 0 | 0 | decenter first |
| 12 | 0 | 11.08 | 15 | 0 | 0 | tilts first |
| 13 | 0 | -18.74 | -25 | 0 | 0 | decenter first |
| 15 | 0 | 18.74 | 25 | 0 | 0 | tilts first |
| 16 | 0 | -18.74 | 0 | 0 | 0 | decenter first |
| 18 | 0 | 18.74 | 0 | 0 | 0 | tilts first |
| 19 | 0 | -18.74 | 0 | 0 | 0 | decenter first |
| 21 | 0 | 18.74 | 0 | 0 | 0 | tilts first |
| 22 | 0 | -18.74 | 0 | 0 | 0 | decenter first |
| 24 | 0 | 18.74 | 0 | 0 | 0 | tilts first |
| 25 | 0 | -18.74 | 0 | 0 | 0 | decenter first |
| 27 | 0 | 18.74 | 0 | 0 | 0 | tilts first |
| 28 | 0 | -18.74 | 0 | 0 | 0 | decenter first |
| 30 | 0 | 18.74 | 0 | 0 | 0 | tilts first |
| 31 | 0 | -18.74 | 0 | 0 | 0 | decenter first |
| 33 | 0 | 18.74 | 0 | 0 | 0 | tilts first |
| 34 | 0 | -18.74 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | angular magnification for small angles, without the sign | position 1 | 0.43 |  | 0.0043 | printed | table of embodiment 3 in text.md |
| magnification_2 | angular magnification for small angles, without the sign | position 2 | 0.63 |  | 0.0063 | printed | table of embodiment 3 in text.md |
| magnification_3 | angular magnification for small angles, without the sign | position 3 | 0.84 |  | 0.0084 | printed | table of embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For the full pupil of the eye the blur is 1.8 to 2.8 thousandths of a radian (rms), in the middle
  and at the ends of the field in x and y, in all three positions. This tests the whole table.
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
