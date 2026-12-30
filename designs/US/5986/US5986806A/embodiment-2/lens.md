# Projection lens tilted by 6 degrees with two freeform faces, 26.8 mm, f/2.8

- lens: US5986806A/embodiment-2
- source: US5986806A
- example: second numerical embodiment
- type: projection
- elements: 10
- surfaces: sphere, freeform Zernike, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 26.83
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon that throws the picture of a small liquid crystal display slantwise down
onto a screen without making it a trapezoid. The display and the screen stand parallel to each
other. The lens body between them is tilted by 6 degrees, and some of its lenses are shifted
sideways. Two faces without an axis of symmetry, the very first one and the one on the lens in front
of the display, take away the errors that the tilt causes. The wide space behind the stop is for the
mirrors that join the three colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- Zernike terms: the sum of the coefficients times Z_j(u, t) is added to the conic with the radius
  and K, with u = r/r_norm and t the angle from the x axis. The order `codev` counts n = 0, 1, 2 and
  so on; within one n first cos(n t), cos((n-2) t) and so on down to m = 0 or 1, then sin with
  rising m. So Z4 = u² cos 2t, Z5 = 2u² - 1, Z6 = u² sin 2t.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A positive
  tilt about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 1500 from surface 1.
- Stop: surface 23, diameter 19.2.
- Fields, object height in mm as (x, y): (0, -75), (0, -375), (0, -600), (450, -75), (450, -375).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | Zernike | infinity | 5 | 1.49171 / 57.4 | surface R1 in the patent |
| 2 | sphere | infinity | 1.5 | air | surface R2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | 55.495 | 11.4 | 1.51633 / 64.2 | surface R3 in the patent |
| 5 | sphere | -2665.348 | 0.2 | air | surface R4 in the patent |
| 6 | sphere | 35.728 | 2.5 | 1.60311 / 60.7 | surface R5 in the patent |
| 7 | sphere | 20.79 | 11.42 | air | surface R6 in the patent |
| 8 | sphere | -65.396 | 2 | 1.60311 / 60.7 | surface R7 in the patent |
| 9 | sphere | 20.733 | 16.65 | air | surface R8 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | 347.32 | 2 | 1.65844 / 50.9 | surface R9 in the patent |
| 12 | sphere | 38.758 | 5.5 | air | surface R10 in the patent |
| 13 | sphere | 50.344 | 8.1 | 1.84666 / 23.4 | surface R11 in the patent |
| 14 | sphere | -95.65 | 15.32 | air | surface R12 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | -67.066 | 2.2 | 1.84666 / 23.4 | surface R13 in the patent |
| 17 | sphere | 37.192 | 13.31 | 1.60311 / 60.7 | surface R14 in the patent |
| 18 | sphere | -31.851 | 0.2 | air | surface R15 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | 70.681 | 5.37 | 1.60311 / 60.7 | surface R16 in the patent |
| 21 | sphere | -182.392 | 15 | air | surface R17 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 56.98 | air | stop, surface R18 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | Zernike | 26.321 | 8 | 1.49171 / 57.4 | surface R19 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity | 6.93307 | air | surface R20 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 25 |
|---|---|---|
| K | 0 | -0.088296 |
| r_norm | 1 | 1 |
| order | codev | codev |
| Z4 | 1.4631E-04 | 6.8440E-04 |
| Z5 | 1.7963E-04 | -1.3390E-05 |
| Z9 | -3.4573E-06 | -1.0908E-05 |
| Z10 | -6.3866E-08 | -3.8723E-06 |
| Z11 | -1.6316E-08 | -4.9714E-07 |
| Z12 | 3.0739E-08 | 3.5785E-07 |
| Z13 | -1.0696E-08 | -3.4535E-07 |
| Z19 | -2.1218E-10 | 1.5015E-09 |
| Z20 | 3.1651E-10 | 1.5685E-08 |
| Z21 | -1.0985E-10 | -1.2846E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -6 | 0 | 0 | decenter first |
| 10 | 0 | -1.055 | 0 | 0 | 0 | decenter first |
| 15 | 0 | 0.361 | 0 | 0 | 0 | decenter first |
| 19 | 0 | 0.38 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 0 | -4 | 0 | 0 | decenter first |
| 24 | 0 | 0 | 10 | 0 | 0 | decenter first |
| 26 | 0 | 0 | 4 | 0 | 0 | decenter first |
| 28 | 0 | 0.484807 | -4 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length from the radii alone | all lenses centered and not tilted, no Zernike terms | 26.83 | mm | 0.03 | printed | second numerical embodiment in text.md |

## Printed but not compared

- Spot diagrams (FIG. 8) and distortion (FIG. 10): only as drawings.

## Notes

- The object distance and the place of the display are not printed. The object distance is a choice.
  With it the picture is sharp 6.95 mm behind the last surface, measured at right angles to the display.
- The stop diameter is worked out from the F-number: a cone of f/2.8 at the display.
- The patent numbers the coefficients C1 to C22. C1 is the conic constant, and each later one
  belongs to the Zernike term with a number one lower in the order of Code V, for r in mm. The
  formula itself is only a picture in the text. This reading was tested by tracing: the picture is
  sharp over the field and stays a rectangle.
- The tilts T are printed as angles against the normal of the display, and each shift S as the
  distance from the common axis of the first lenses. The coordinate breaks here are the steps from
  one surface to the next. The space behind the stop runs along a line tilted by 10 degrees, as the
  text says.
- The table prints the same labels D1, N1 and S1 in most lines. The order of the lines gives the
  surface.
- Traced with the full f/2.8 beam for five points of the screen, the light of each point meets
  within 17 to 26 um (rms radius). A line 450 mm wide on the screen is 7.92 mm wide at one edge of
  the display and 7.79 mm in its middle, so there is hardly any trapezoid.
- The numbers were read by an AI from the text of the patent and traced before they were taken.
