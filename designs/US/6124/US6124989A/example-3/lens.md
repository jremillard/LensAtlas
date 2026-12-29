# Folded camera lens, one plastic prism with 4 free-form faces, f = 7.08 mm, F/2.8

- lens: US6124989A/example-3
- source: US6124989A
- example: example 3, in text.md
- type: camera lens
- elements: 1
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.08
- f_number: 2.8
- half_field_deg: 19.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens that is one single piece of plastic, by Olympus. The light enters through one face of
the prism, is reflected twice inside and leaves through the fourth face. All four faces are
free-form surfaces that share the work of the lenses. It was meant for a digital camera or for the
finder of a camera.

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

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter 2.53.
- Fields, field angle in deg as (x, y): (0, 0), (19.1, 0), (0, 14.6), (0, -14.6).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5.65 | air | reference plane |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | 8.6333 | 0 | 1.4924 / 81.8 | surface 2 in the patent |
| 4 | coordinate break |  | 7.09 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | 53.0552 | 0 | mirror | surface 3 in the patent, stop |
| 7 | coordinate break |  | -5.99 |  |  |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -14.9591 | 0 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 5.6 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | 35.204 | 0 | air | surface 5 in the patent |
| 13 | coordinate break |  | 7.75394048 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 6 | surface 9 | surface 12 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -6.4778E-02 | 1.4685E-02 | 2.0093E-03 | 3.0501E-02 |
| x^0 y^2 | -2.832E-02 | 2.7364E-02 | 2.1687E-03 | 3.3744E-02 |
| x^2 y^1 | -1.1809E-04 | -1.6258E-03 | -1.0307E-04 | -2.0778E-03 |
| x^0 y^3 | -2.5662E-03 | -2.2156E-03 | 3.6479E-05 | 4.1767E-04 |
| x^4 y^0 | -2.9623E-04 | 6.5683E-05 | -1.1352E-05 | 3.5757E-04 |
| x^2 y^2 | -4.1338E-04 | 7.6575E-04 | -6.045E-05 | 1.9081E-03 |
| x^0 y^4 | -1.8251E-04 | 2.4536E-04 | -8.5671E-06 | 3.2298E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -36.27 | 0 | 0 | decenter first |
| 4 | 0 | 0 | 36.27 | 0 | 0 | tilts first |
| 5 | 0 | 1.63 | 15.51 | 0 | 0 | decenter first |
| 7 | 0 | -1.63 | -15.51 | 0 | 0 | tilts first |
| 8 | 0 | 7.4 | -152.74 | 0 | 0 | decenter first |
| 10 | 0 | -7.4 | 152.74 | 0 | 0 | tilts first |
| 11 | 0 | 6.35 | -7.31 | 0 | 0 | decenter first |
| 13 | 0 | -6.35 | 7.31 | 0 | 0 | tilts first |
| 14 | 0 | 3.53239338 | 19.97 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| x | half width of the picture, x of the chief ray | field (19.1, 0) deg | 2.4 | mm | 0.08 | printed | image height 4.8 x 3.6 mm in text.md |
| y | half height of the picture, half the distance between the y of the two chief rays | fields (0, 14.6) and (0, -14.6) deg | 1.8 | mm | 0.08 | printed | image height 4.8 x 3.6 mm in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- C_4 (x^2) and C_6 (y^2) of the first free-form surface are printed as +6.4778e-2 and +2.8320e-2.
  In the other two examples both are negative. With minus signs the pictures of all points are sharp
  within 0.02 mm rms, and the picture has the printed size 4.8 x 3.6 mm. With the printed signs
  there is no picture at all. So the minus signs are used.
- The Z of the fourth surface is printed as "12.3 5", read as 12.35.
- The spots are 0.010 mm rms on the axis and 0.015 mm or less at the edges of the picture. This
  tests the whole table.
- The patent gives the focal length 7.08 mm. It is not an expected value, because such a prism has a
  slightly different one in x and y.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of surface 1. So each
  surface stands between two coordinate breaks, and the second one undoes the first. A thickness is
  the step in Z to the next surface and is negative where the light turns back.
- A positive tilt alpha of the patent turns the z axis towards +y; the sign is reversed here.
- The coefficients C_4, C_6, C_8, C_10, C_11, C_13, C_15 of the patent belong to x^2, y^2, x^2 y,
  y^3, x^4, x^2 y^2, y^4.
- The table was read by an AI from the text of the patent and traced with a 3D ray tracer of its own
  before it was taken.
