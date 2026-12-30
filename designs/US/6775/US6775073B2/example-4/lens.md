# Zoom viewfinder with prisms, 40 to 10 degrees high, image erected by reflections

- lens: US6775073B2/example-4
- source: US6775073B2
- example: Example 4, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: finite
- half_field_deg: 23.5
- wavelength_um: 0.58756
- reading: AI

## Description

A real-image viewfinder for a camera, by Olympus: four lenses, a free-form prism and a free-form
eyepiece prism. The front lenses form a small upside-down image in the middle; the reflections in
the prisms turn it upright, and the last prism, with three free-form faces, is the eyepiece. Two
faces of it are used twice or as mirrors. Zooming moves the front lenses. The object is 3 m away
and the light leaves nearly parallel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 3000 from surface 1.
- Stop: surface 30, the pupil of the eye, diameter 4 in all positions.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

| position | d2 | d4 | d6 | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|
| 1 | 0.511 | 2.0398 | 5.0442 | 23.5 | 13.66 | 19.84 |
| 2 | 2.805 | 0.98 | 3.81 | 12.7 | 7.16 | 10.57 |
| 3 | 4.1916 | 2.9204 | 0.483 | 6.3 | 3.51 | 5.2 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 8.6828 | 2.135 | 1.5254 / 55.8 | surface 1 in the patent |
| 2 | even asphere | -11.0433 | d2 | air | surface 2 in the patent |
| 3 | sphere | -6.4453 | 0.56 | 1.5842 / 30.5 | surface 3 in the patent |
| 4 | even asphere | 3.8945 | d4 | air | surface 4 in the patent |
| 5 | even asphere | -3.7565 | 0.56 | 1.4923 / 57.8 | surface 5 in the patent |
| 6 | sphere | -10.4378 | d6 | air | surface 6 in the patent |
| 7 | even asphere | 8.5611 | 2.1 | 1.5254 / 55.8 | surface 7 in the patent |
| 8 | even asphere | -4.7696 | 0.21 | air | surface 8 in the patent |
| 9 | XY polynomial | infinity | 3.867 | 1.5254 / 55.8 | surface 9 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -5.2821447 | mirror | mirror inside the prism, surface 10 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | -2.969304 | mirror | mirror inside the prism, surface 11 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 5.0183861 | mirror | mirror inside the prism, surface 12 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 0.0019537 | air | surface 13 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | 1.05 | air | surface 14 in the patent |
| 20 | sphere | infinity | 4.596 | air | surface 15 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | XY polynomial | infinity | 6.5549291 | 1.5254 / 55.8 | surface 16 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | infinity | -4.9904208 | mirror | mirror inside the prism, surface 17 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | XY polynomial | infinity | 5.475792 | mirror | mirror inside the prism, surface 18 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | XY polynomial | infinity | 21.6640349 | air | surface 19 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity |  |  | stop, place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -19.215 | -5.038900E-04 | 3.294700E-05 | -5.602600E-07 | -1.425700E-08 |
| 4 | -3.6338 | -0.005256 | 0.001724 | -7.090700E-04 | 8.007200E-05 |
| 5 | 0.45341 | 0.0024896 | -0.0018064 | 4.794200E-04 | -6.207000E-05 |
| 7 | -6.5183 | -0.002397 | -2.330800E-04 | 2.100500E-05 | -9.624100E-07 |
| 8 | -0.74487 | 0.0014348 | -3.422200E-04 | 2.375300E-05 | -1.060500E-06 |

| term | surface 9 | surface 11 | surface 13 | surface 17 | surface 22 | surface 24 | surface 26 | surface 28 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.018916 | -0.0021554 | -0.0015112 | -0.0015112 | -0.015817 | 0.016235 | 0.022555 | 0.016235 |
| x^0 y^2 | -0.014868 | -8.740700E-04 | 1.241000E-04 | 1.241000E-04 | 0.058837 | 0.0069315 | 0.017891 | 0.0069315 |
| x^2 y^1 | -6.054900E-05 | -3.550100E-05 | -3.415400E-05 | -3.415400E-05 | -0.0033444 | -0.0010942 | -2.396500E-04 | -0.0010942 |
| x^0 y^3 | -1.076300E-04 | -9.518100E-05 | -4.950100E-05 | -4.950100E-05 | -0.0060309 | -6.440600E-04 | -1.108100E-04 | -6.440600E-04 |
| x^4 y^0 | 0.0027169 | 1.078300E-04 | 6.285000E-05 | 6.285000E-05 | -0.0021897 | -1.926700E-05 | 1.402100E-05 | -1.926700E-05 |
| x^2 y^2 | 0.0047139 | 3.369600E-05 | 7.801100E-06 | 7.801100E-06 | 0.0015343 | 2.727200E-05 | 8.034800E-06 | 2.727200E-05 |
| x^0 y^4 | 0.0026769 | 2.641700E-05 | 8.509700E-06 | 8.509700E-06 | 7.323900E-05 | 2.390400E-05 | -6.465400E-06 | 2.390400E-05 |
| x^4 y^1 |  |  |  |  | 6.276000E-04 |  | -2.371400E-06 |  |
| x^2 y^3 |  |  |  |  | -2.202000E-04 |  | -5.337700E-07 |  |
| x^0 y^5 |  |  |  |  |  |  | -5.811000E-08 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 10 | 0 | 0 | 38 | 0 | 0 | decenter first |
| 12 | 0 | 4.1230237 | -82.949 | 0 | 0 | decenter first |
| 14 | 0 | 4.9478135 | 29.452 | 0 | 0 | decenter first |
| 16 | 0 | -2.8484076 | -29.452 | 0 | 0 | decenter first |
| 18 | 0 | 4.9547009 | -0.254 | 0 | 0 | decenter first |
| 21 | 0 | -2.88 | -29.376 | 0 | 0 | decenter first |
| 23 | 0 | 1.2824515 | 76.576 | 0 | 0 | decenter first |
| 25 | 0 | 2.2715417 | 21.519 | 0 | 0 | decenter first |
| 27 | 0 | -0.2826712 | -21.519 | 0 | 0 | decenter first |
| 29 | 0 | 4.6973144 | -1.687 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_x1 | magnification, tangent of the angle behind divided by the tangent in front | position 1, field (13.66, 0) | 0.43 |  | 0.0091 | printed | text, data of the example |
| m_y1 | magnification, tangent of the angle behind divided by the tangent in front, mean of the two sides | position 1, fields (0, 19.84) and (0, -19.84) | 0.43 |  | 0.0043 | printed | text, data of the example |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Behind the eye the patent puts an ideal lens and an image plane for its own calculation. They
  are left out here.
- The text prints the magnifications 0.43, 0.61 and 0.99, but this is a copy of the line of
  example 3. Only the first one agrees with the printed focal length (6.13 mm divided by 14.12 mm)
  and the trace. The other two are not used.
- Traced magnification in x and y: 0.436 and 0.430; 0.885 and 0.913; 1.759 and 1.803. The light of
  each point leaves within 0.05 to 2.11 degrees (rms in one direction).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
