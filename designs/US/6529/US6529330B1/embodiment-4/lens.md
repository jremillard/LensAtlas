# Zoom viewfinder with free-form prisms, two bending prisms and lenses

- lens: US6529330B1/embodiment-4
- source: US6529330B1
- example: embodiment 4, in text.md
- type: viewfinder
- elements: 6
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
- Stop: surface 30.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 31, plane.

| position | stop diameter | half field (deg) | d6 | d16 | d26 |
|---|---|---|---|---|---|
| 1 | 4 | 19.1 | 17.99 | 1.05 | 3.58 |
| 2 | 4 | 13 | 9.09 | 3.41 | 10.12 |
| 3 | 4 | 9.8 | 6.15 | 1.01 | 15.46 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 17.611 | 6.85 | 1.49171 / 57.4 | surface 1 in the patent |
| 2 | asphere | -10 | 6 | air | surface 2 in the patent |
| 3 | asphere | 10.981 | 1.5 | 1.49171 / 57.4 | surface 3 in the patent |
| 4 | sphere | 15 | 4.51 | air | surface 4 in the patent |
| 5 | sphere | infinity | 0.5 | 1.49171 / 57.4 | surface 5 in the patent |
| 6 | sphere | infinity | d6 | air | surface 6 in the patent |
| 7 | sphere | -205.762 | 8 | 1.5831 / 30.2 | surface 7 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | mirror | surface 8 in the patent |
| 10 | coordinate break |  | -6.43 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | mirror | surface 9 in the patent |
| 13 | coordinate break |  | 8 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | asphere | 11.789 | 0 | air | surface 10 in the patent |
| 16 | coordinate break |  | d16 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | -19.79 | 0 | 1.49171 / 57.4 | surface 11 in the patent |
| 19 | coordinate break |  | 8 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 0 | mirror | surface 12 in the patent |
| 22 | coordinate break |  | -6.43 |  |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | infinity | 0 | mirror | surface 13 in the patent |
| 25 | coordinate break |  | 8 |  |  |
| 26 | sphere | -17.877 | d26 | air | surface 14 in the patent |
| 27 | sphere | infinity | 23.04 | air | surface 15 in the patent |
| 28 | sphere | 26.564 | 7 | 1.49171 / 57.4 | surface 16 in the patent |
| 29 | asphere | -15.409 | 30 | air | surface 17 in the patent |
| 30 | sphere | infinity | -1000 | air | surface 18 in the patent, pupil of the eye, stop |
| 31 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -1.185 | 9.90007E-05 |
| 3 | -1.127 | 7.453E-05 |
| 15 | -0.331 | -1.50393E-05 |
| 29 | -0.983 | 2.95274E-05 |

| term | surface 9 | surface 12 | surface 21 | surface 24 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 3.05192E-03 | 1.39559E-02 | -1.62511E-02 | -8.75765E-03 |
| x^0 y^2 | 1.40625E-03 | 1.08972E-02 | -1.29915E-02 | -6.26017E-03 |
| x^2 y^1 | 1.27506E-04 | 8.16204E-05 | -5.5122E-05 | -1.94241E-04 |
| x^0 y^3 | 1.75915E-04 | 9.75587E-05 | -3.58037E-05 | -1.70158E-04 |
| x^4 y^0 | 1.52362E-05 | 4.14111E-06 | -5.17807E-06 | -9.17807E-06 |
| x^2 y^2 | 1.57447E-05 | 1.77884E-06 | -1.03872E-05 | -2.08647E-05 |
| x^0 y^4 | 1.3029E-05 | 2.21458E-06 | -3.69417E-06 | -8.44726E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 8 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 25 | 0 | 0 | tilts first |
| 11 | 0 | -7.66 | -25 | 0 | 0 | decenter first |
| 13 | 0 | 7.66 | 25 | 0 | 0 | tilts first |
| 14 | 0 | -7.66 | 0 | 0 | 0 | decenter first |
| 16 | 0 | 7.66 | 0 | 0 | 0 | tilts first |
| 17 | 0 | -7.66 | 0 | 0 | 0 | decenter first |
| 19 | 0 | 7.66 | 0 | 0 | 0 | tilts first |
| 20 | 0 | -7.66 | 25 | 0 | 0 | decenter first |
| 22 | 0 | 7.66 | -25 | 0 | 0 | tilts first |
| 23 | 0 | 0 | 25 | 0 | 0 | decenter first |
| 25 | 0 | 0 | -25 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | angular magnification for small angles, without the sign | position 1 | 0.43 |  | 0.0043 | printed | table of embodiment 4 in text.md |
| magnification_2 | angular magnification for small angles, without the sign | position 2 | 0.64 |  | 0.0064 | printed | table of embodiment 4 in text.md |
| magnification_3 | angular magnification for small angles, without the sign | position 3 | 0.85 |  | 0.0085 | printed | table of embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For the full pupil of the eye the blur is 0.1 to 0.6 thousandths of a radian (rms), in the middle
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
