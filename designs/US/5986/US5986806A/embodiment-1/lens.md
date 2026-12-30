# Projection lens tilted by 6 degrees with two freeform faces, 26.8 mm, f/2.8

- lens: US5986806A/embodiment-1
- source: US5986806A
- example: first numerical embodiment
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
- Stop: surface 22, diameter 19.2.
- Fields, object height in mm as (x, y): (0, -75), (0, -375), (0, -600), (450, -75), (450, -375).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | Zernike | infinity | 5 | 1.49171 / 57.4 | surface R1 in the patent |
| 2 | sphere | infinity | 1.5 | air | surface R2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | 55.495 | 11.4 | 1.51633 / 64.2 | surface R3 in the patent |
| 5 | sphere | -2665.348 | 0.2 | air | surface R4 in the patent |
| 6 | sphere | 35.728 | 2.5 | 1.60311 / 60.3 | surface R5 in the patent |
| 7 | sphere | 20.79 | 11.42 | air | surface R6 in the patent |
| 8 | sphere | -65.396 | 2 | 1.60311 / 60.7 | surface R7 in the patent |
| 9 | sphere | 20.733 | 16.65 | air | surface R8 in the patent |
| 10 | sphere | 347.32 | 2 | 1.65844 / 50.9 | surface R9 in the patent |
| 11 | sphere | 38.758 | 5.5 | air | surface R10 in the patent |
| 12 | sphere | 50.344 | 8.1 | 1.84666 / 23.4 | surface R11 in the patent |
| 13 | sphere | -95.65 | 15.32 | air | surface R12 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -67.066 | 2.2 | 1.84666 / 23.4 | surface R13 in the patent |
| 16 | sphere | 37.192 | 13.31 | 1.60311 / 60.7 | surface R14 in the patent |
| 17 | sphere | -31.851 | 0.2 | air | surface R15 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | 70.681 | 5.37 | 1.60311 / 60.7 | surface R16 in the patent |
| 20 | sphere | -182.392 | 15 | air | surface R17 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity | 56.98 | air | stop, surface R18 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | Zernike | 26.321 | 8 | 1.49171 / 57.4 | surface R19 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | sphere | infinity | 7.381974 | air | surface R20 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 24 |
|---|---|---|
| K | 0 | 0.017707 |
| r_norm | 1 | 1 |
| order | codev | codev |
| Z4 | 1.5192E-04 | 5.6876E-04 |
| Z5 | -2.4194E-04 | -9.6456E-05 |
| Z9 | -5.5662E-06 | -1.2043E-05 |
| Z10 | 4.2100E-08 | 3.4429E-06 |
| Z11 | -7.7006E-09 | -7.6207E-07 |
| Z12 | 2.3985E-08 | 6.3333E-07 |
| Z13 | 6.0281E-09 | -1.3500E-07 |
| Z19 | -8.5620E-11 | -1.2126E-08 |
| Z20 | 2.6750E-10 | 1.6131E-08 |
| Z21 | -5.8574E-11 | -1.8725E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -6 | 0 | 0 | decenter first |
| 14 | 0 | -0.5 | 0 | 0 | 0 | decenter first |
| 18 | 0 | -2.21 | 0 | 0 | 0 | decenter first |
| 21 | 0 | 0 | -4 | 0 | 0 | decenter first |
| 23 | 0 | 0 | 10 | 0 | 0 | decenter first |
| 25 | 0 | 0 | 4 | 0 | 0 | decenter first |
| 27 | 0 | 0.516198 | -4 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length from the radii alone | all lenses centered and not tilted, no Zernike terms | 26.83 | mm | 0.03 | printed | first numerical embodiment in text.md |

## Printed but not compared

- Spot diagrams (FIG. 7) and distortion (FIG. 9): only as drawings.

## Notes

- The object distance and the place of the display are not printed. The object distance is a choice.
  With it the picture is sharp 7.4 mm behind the last surface, measured at right angles to the display.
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
- R4 is printed 2665.348 here and -2665.348 in the second embodiment. Only the minus sign gives the
  printed focal length (26.83, against 26.44), so it is used. The text calls this lens positive in
  both.
- Traced with the full f/2.8 beam for five points of the screen, the light of each point meets
  within 12 to 19 um (rms radius). A line 450 mm wide on the screen is 7.48 mm wide at one edge of
  the display and 7.39 mm in its middle, so there is hardly any trapezoid.
- The numbers were read by an AI from the text of the patent and traced before they were taken.
