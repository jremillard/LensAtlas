# Laser scanner with a freeform prism, 47 degrees

- lens: US6795223B2/example-4
- source: US6795223B2
- example: Example 4, in text.md
- type: laser scanning lens, folded
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A scanner that paints a picture with a light point. The light of a laser diode goes through a
small plastic prism with free curved faces, is thrown to a tiny moving mirror, comes back into the
same prism and leaves it for the screen. The table runs backwards, from the screen to the laser
diode. By Olympus, from the patent "Scanning optical system".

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
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 15, diameter 1.1.
- Fields, field angle in deg as (x, y): (0, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 5.5 | 1.5254 / 56.3 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -3.6878603 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 2.052887 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 0.5036811 | air | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 0.2407748 | 1.5254 / 56.3 | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 0.0037846 | 1001 / -3.45 | diffractive surface, as a thin layer of very high index, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 0.8518942 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | -1.0334358 | mirror | stop, scanning mirror, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -0.0037838 | 1001 / -3.45 | diffractive surface, as a thin layer of very high index, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | -0.240776 | 1.5254 / 56.3 | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | -0.5166379 | air | surface 11 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | -4.0228012 | 1.5254 / 56.3 | surface 12 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 5.2104583 | mirror | mirror inside the prism, surface 13 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | XY polynomial | infinity | 0.8822957 | air | surface 14 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 | surface 13 | surface 17 | surface 23 | surface 25 | surface 27 |
|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0051153 | 0.014932 | -0.0029939 | 0.014932 | -6.159600E-07 | -6.159600E-07 | 0.014932 | 0.023949 | -1.0093 |
| x^0 y^2 | 0.013925 | -0.001954 | -0.011909 | -0.001954 | 3.417500E-06 | 3.417500E-06 | -0.001954 | 0.033604 | -0.24736 |
| x^2 y^1 | -0.0073841 | 0.0044504 | 0.012713 | 0.0044504 | -3.252300E-06 | -3.252300E-06 | 0.0044504 | -5.794300E-04 | -1.4848 |
| x^0 y^3 | -0.011875 | -0.0024909 | -9.005100E-04 | -0.0024909 | -9.305200E-07 | -9.305200E-07 | -0.0024909 | 9.677800E-04 | -0.01326 |
| x^4 y^0 | -7.585300E-05 | 6.131900E-05 | -1.311000E-04 | 6.131900E-05 | -4.078300E-07 | -4.078300E-07 | 6.131900E-05 | -8.483400E-04 | 0.29043 |
| x^2 y^2 | 0.0012571 | 8.867300E-04 | -0.0045404 | 8.867300E-04 | -5.966000E-06 | -5.966000E-06 | 8.867300E-04 | -0.0042016 | -0.89842 |
| x^0 y^4 | 0.0016283 | -2.832300E-04 | 5.268100E-04 | -2.832300E-04 | -2.386300E-06 | -2.386300E-06 | -2.832300E-04 | 2.394600E-04 | 0.052718 |
| x^4 y^1 | 5.623200E-05 | 7.396800E-06 | 4.096200E-05 | 7.396800E-06 | -2.854100E-07 | -2.854100E-07 | 7.396800E-06 | -0.0030987 |  |
| x^2 y^3 | 2.011000E-04 | 4.586400E-05 | 0.00115 | 4.586400E-05 | -1.936500E-06 | -1.936500E-06 | 4.586400E-05 | 0.0024318 |  |
| x^0 y^5 | -4.846800E-04 | -2.317100E-06 | 7.271800E-05 | -2.317100E-06 | -5.834800E-07 | -5.834800E-07 | -2.317100E-06 | -4.924200E-04 |  |
| x^6 y^0 | 9.017100E-07 | 5.296100E-08 | -1.227400E-06 | 5.296100E-08 |  |  | 5.296100E-08 | 7.048100E-04 |  |
| x^4 y^2 | -1.117100E-05 | -4.505700E-07 | -7.726100E-06 | -4.505700E-07 |  |  | -4.505700E-07 | -0.0024279 |  |
| x^2 y^4 | -2.016900E-05 | -2.477100E-06 | -1.042700E-04 | -2.477100E-06 |  |  | -2.477100E-06 | -0.0013842 |  |
| x^0 y^6 | 6.536900E-05 | 1.854000E-06 | -2.289600E-05 | 1.854000E-06 |  |  | 1.854000E-06 | 1.627900E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.62 | 50.08 | 0 | 0 | decenter first |
| 4 | 0 | -1.4778655 | 37.05 | 0 | 0 | decenter first |
| 6 | 0 | 3.4014784 | -37.05 | 0 | 0 | decenter first |
| 8 | 0 | -1.0342656 | 0.72 | 0 | 0 | decenter first |
| 10 | 0 | 0.3585073 | -0.000185 | 0 | 0 | decenter first |
| 12 | 0 | 0.7324518 | 0.000061 | 0 | 0 | decenter first |
| 14 | 0 | -1.2496705 | 8.820124 | 0 | 0 | decenter first |
| 16 | 0 | 1.1042692 | -8.820124 | 0 | 0 | decenter first |
| 18 | 0 | -0.7324518 | -0.000061 | 0 | 0 | decenter first |
| 20 | 0 | -0.3585065 | 0.000185 | 0 | 0 | decenter first |
| 22 | 0 | 1.0278547 | -0.72 | 0 | 0 | decenter first |
| 24 | 0 | -2.5014937 | 17.27 | 0 | 0 | decenter first |
| 26 | 0 | -2.0550484 | 39.99 | 0 | 0 | decenter first |
| 28 | 0 | -0.0073746 | -23.6 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop meets the plane of the laser diode, distance from its middle | (0, 0) | 0 | mm | 0.01 | printed | place of the image in the table |

## Printed but not compared

- The path of the light point while the mirror moves: only as curves in figures.

## Notes

- Check: a beam that fills the stop was traced from the middle of the screen to the laser diode.
  It meets there within 0.0006 mm (rms diameter).
- The table marks the mirror only as the stop. The text says that it is the moving mirror
  ("optical deflection means"), so its row is a mirror here.
- The field of 47 degrees wide and 36 degrees high comes from tilting the mirror. The table has
  the mirror in its middle position, where only the middle of the screen is seen. So the field
  here is only (0, 0).
- The diffractive surface is a thin layer with the index 1001, as in the patent (Sweatt model).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
