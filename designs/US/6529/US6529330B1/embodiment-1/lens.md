# Zoom viewfinder with free-form prisms, one bending prism

- lens: US6529330B1/embodiment-1
- source: US6529330B1
- example: embodiment 1, in text.md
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

| position | stop diameter | half field (deg) | d2 | d12 |
|---|---|---|---|---|
| 1 | 4.5 | 19.1 | 21.52 | 10.33 |
| 2 | 4.5 | 13 | 9.62 | 14.18 |
| 3 | 4.5 | 9.8 | 3.69 | 18.08 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | asphere | 1302.386 | 2 | 1.5831 / 30.2 | surface 1 in the patent |
| 2 | asphere | 11.823 | d2 | air | surface 2 in the patent |
| 3 | sphere | 10.032 | 7.8 | 1.49171 / 57.4 | surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | mirror | surface 4 in the patent |
| 6 | coordinate break |  | -5.78 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | mirror | surface 5 in the patent |
| 9 | coordinate break |  | 7.5 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | asphere | -12 | 0 | air | surface 6 in the patent |
| 12 | coordinate break |  | d12 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity | 0 | 1.49171 / 57.4 | surface 7 in the patent |
| 15 | coordinate break |  | 0.6 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0 | air | surface 8 in the patent |
| 18 | coordinate break |  | 2.54 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 0 | 1.5709 / 33.8 | surface 9 in the patent |
| 21 | coordinate break |  | 24 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 0 | air | surface 10 in the patent |
| 24 | coordinate break |  | 0.25 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | sphere | 20.045 | 0 | 1.49171 / 57.4 | surface 11 in the patent |
| 27 | coordinate break |  | 8 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | asphere | -19.55 | 0 | air | surface 12 in the patent |
| 30 | coordinate break |  | 31.49 |  |  |
| 31 | coordinate break |  | 0 |  |  |
| 32 | sphere | infinity | 0 | air | surface 13 in the patent, pupil of the eye, stop |
| 33 | coordinate break |  | -1000 |  |  |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 37908.845 | 1.48677E-04 | -7.7706E-07 |
| 2 | 1.211 | 1.23833E-04 | -2.91939E-06 |
| 11 | 1.44 | 4.40479E-05 | 2.01322E-06 |
| 29 | -0.67 | 4.5125E-05 | 9.22065E-08 |

| term | surface 5 | surface 8 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -5.72436E-04 | 2.5089E-04 |
| x^0 y^2 | -4.8735E-04 | 2.18268E-04 |
| x^2 y^1 | -2.83694E-06 | -1.08893E-05 |
| x^0 y^3 | 6.13117E-06 | 4.23121E-06 |
| x^4 y^0 | 3.92457E-05 | -5.32581E-05 |
| x^2 y^2 | 7.88775E-05 | -7.87687E-05 |
| x^0 y^4 | 2.66756E-05 | -3.63165E-05 |
| x^4 y^1 | -5.94753E-07 | -2.52894E-07 |
| x^2 y^3 | -1.68269E-06 | -1.84747E-06 |
| x^0 y^5 | -8.0893E-07 | -1.11203E-06 |
| x^6 y^0 | -1.79143E-06 | 3.32152E-07 |
| x^4 y^2 | -7.30506E-06 | -3.97419E-07 |
| x^2 y^4 | -5.49336E-06 | 5.56613E-07 |
| x^0 y^6 | -8.30314E-07 | 1.17134E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 6 | 0 | 0 | 25 | 0 | 0 | tilts first |
| 7 | 0 | -6.89 | -25 | 0 | 0 | decenter first |
| 9 | 0 | 6.89 | 25 | 0 | 0 | tilts first |
| 10 | 0 | -6.89 | 0 | 0 | 0 | decenter first |
| 12 | 0 | 6.89 | 0 | 0 | 0 | tilts first |
| 13 | 0 | -6.89 | 0 | 0 | 0 | decenter first |
| 15 | 0 | 6.89 | 0 | 0 | 0 | tilts first |
| 16 | 0 | -6.89 | 0 | 0 | 0 | decenter first |
| 18 | 0 | 6.89 | 0 | 0 | 0 | tilts first |
| 19 | 0 | -6.89 | 0 | 0 | 0 | decenter first |
| 21 | 0 | 6.89 | 0 | 0 | 0 | tilts first |
| 22 | 0 | -6.89 | 0 | 0 | 0 | decenter first |
| 24 | 0 | 6.89 | 0 | 0 | 0 | tilts first |
| 25 | 0 | -6.89 | 0 | 0 | 0 | decenter first |
| 27 | 0 | 6.89 | 0 | 0 | 0 | tilts first |
| 28 | 0 | -6.89 | 0 | 0 | 0 | decenter first |
| 30 | 0 | 6.89 | 0 | 0 | 0 | tilts first |
| 31 | 0 | -6.89 | 0 | 0 | 0 | decenter first |
| 33 | 0 | 6.89 | 0 | 0 | 0 | tilts first |
| 34 | 0 | -6.89 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | angular magnification for small angles | position 1 | -0.44 |  | 0.0141 | printed | table of embodiment 1 in text.md |
| magnification_2 | angular magnification for small angles | position 2 | -0.65 |  | 0.0196 | printed | table of embodiment 1 in text.md |
| magnification_3 | angular magnification for small angles | position 3 | -0.86 |  | 0.0257 | printed | table of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For the full pupil of the eye the blur is 0.3 to 0.8 thousandths of a radian (rms), in the middle
  and at the ends of the field in x and y, in all three positions. This tests the whole table.
- The long glass block (surfaces 9 and 10 in the patent) stands for the unfolded prism that turns
  the picture upright. So the calculated picture is upside down and the magnification negative.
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
