# Zoom lens with a deformable mirror that corrects the focus, 4.42 to 13.16 mm, embodiment 5

- lens: US6859332B2/embodiment-5
- source: US6859332B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 6
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for small cameras by Olympus. Behind the first lens a thin mirror folds the light by
90 degrees. Electrodes bend the mirror, and this keeps the picture sharp while other lenses move
for the zoom, and also when the object comes as near as 300 mm. A bent mirror that is hit at a
slant makes errors of its own, so the lenses are shifted a little to the side to cancel them.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After the mirror the light runs the other way, so distances and radii change their sign. The
  material after a mirror is the one before it.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K = 0 is a sphere.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i
  y^j. In the patent they are called C4 (x²), C6 (y²), C8 (x²y), C10 (y³), C11 (x⁴), C13 (x²y²),
  C15 (y⁴), C17 (x⁴y), C19 (x²y³), C21 (y⁵).
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y.
  Its thickness follows the new z axis.
- The mirror changes its shape, C4 and so on, and its place at every position. The columns y6 and
  d6 are its shifts along its own y and z (Y and Z in the patent). "-y6" is the same number with
  the other sign.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Aperture: see the table.
- Field: not given.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 32, plane.

| position | object distance | d6 | y6 | d7 | d12 | d20 | d22 | C4 | C6 | C8 | C10 | C11 | C13 | C15 | C17 | C19 | C21 | F-number |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 0.0057 | 0.142 | -0.0057 | -14.961 | -1.703 | -2 | -4.776000E-04 | -2.414000E-04 | -1.982000E-06 | -3.305000E-07 | 1.132000E-06 | -1.604000E-06 | -1.538000E-07 | -4.046000E-07 | -2.641000E-07 | -9.612000E-08 | 2.4 |
| 2 | infinity | 0.0027 | 0.672 | -0.0027 | -8.351 | -1.5 | -8.817 | -2.056000E-04 | -1.154000E-04 | -1.437000E-05 | -7.974000E-06 | -1.566000E-06 | -4.161000E-06 | -7.522000E-07 | -3.576000E-07 | -3.961000E-07 | 4.907000E-09 | not given |
| 3 | infinity | 0.0009 | 0.76 | -0.0009 | -1.8 | -8.516 | -8.354 | -1.084000E-04 | -6.409000E-05 | -7.319000E-06 | -3.597000E-06 | 2.669000E-06 | 8.574000E-07 | 4.315000E-07 | 2.110000E-07 | -6.849000E-10 | 4.198000E-08 | 4.9 |
| 4 | 300 | 0.0096 | 0.282 | -0.0096 | -14.961 | -1.703 | -2 | -7.932000E-04 | -4.046000E-04 | -1.080000E-05 | -6.195000E-06 | 7.647000E-07 | -1.144000E-06 | -5.910000E-07 | -7.934000E-07 | 1.109000E-06 | -1.375000E-07 | 2.4 |
| 5 | 300 | 0.0068 | 0.747 | -0.0068 | -8.351 | -1.5 | -8.817 | -5.303000E-04 | -2.919000E-04 | -2.969000E-05 | -1.844000E-05 | -3.238000E-06 | -2.868000E-06 | -2.189000E-06 | -5.708000E-07 | 4.289000E-07 | -1.488000E-07 | not given |
| 6 | 300 | 0.0048 | 0.416 | -0.0048 | -1.8 | -8.516 | -8.354 | -4.321000E-04 | -2.373000E-04 | -2.667000E-05 | -1.165000E-05 | 2.482000E-06 | -3.435000E-07 | 1.410000E-06 | 3.467000E-07 | 7.533000E-08 | 2.320000E-07 | 4.9 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | XY polynomial | -46.082 | 1.5 | 1.8211 / 24.1 | surface 2 in the patent |
| 3 | even asphere | 6.918 | -1.5 | air | surface 3 in the patent |
| 4 | sphere | infinity | 7.6 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | coordinate break |  | d6 |  |  |
| 7 | XY polynomial | infinity | d7 | mirror | deformable mirror, surface 6 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | coordinate break |  | -5.7 |  |  |
| 10 | sphere | -25.824 | -2.5 | 1.8467 / 23.8 | surface 9 in the patent |
| 11 | sphere | 14.376 | -1.1 | 1.801 / 35 | surface 10 in the patent |
| 12 | sphere | -36.23 | d12 | air | surface 11 in the patent |
| 13 | sphere | infinity | -0.3 | air | stop, surface 12 in the patent |
| 14 | even asphere | -10.876 | -2.54 | 1.7433 / 49.3 | surface 13 in the patent |
| 15 | even asphere | -19.313 | -0.15 | air | surface 14 in the patent |
| 16 | sphere | -7.503 | -4 | 1.497 / 81.6 | surface 15 in the patent |
| 17 | sphere | 20.632 | -1.26 | air | surface 16 in the patent |
| 18 | sphere | -21.137 | -2.6 | 1.497 / 81.6 | surface 17 in the patent |
| 19 | sphere | 5.54 | -1 | 1.8211 / 24.1 | surface 18 in the patent |
| 20 | even asphere | -10.459 | d20 | air | surface 19 in the patent |
| 21 | sphere | -14.818 | -1 | 1.7725 / 49.6 | surface 20 in the patent |
| 22 | sphere | -7.945 | d22 | air | surface 21 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | -13.918 | -2.83 | 1.5831 / 59.4 | surface 22 in the patent |
| 25 | even asphere | 8.832 | -1 | air | surface 23 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity | -1 | 1.5477 / 62.8 | surface 24 in the patent |
| 28 | sphere | infinity | -0.5 | air | surface 25 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity | -0.5 | 1.5163 / 64.1 | surface 26 in the patent |
| 31 | sphere | infinity | -0.5 | air | surface 27 in the patent |
| 32 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.027000E-04 | -9.449200E-07 | -3.211100E-07 | 5.604200E-09 |
| 14 | 0 | 1.455300E-06 | 6.979200E-07 | 8.702600E-08 | 1.813900E-10 |
| 15 | 0 | -1.432600E-04 | -4.059600E-07 | 1.531700E-07 | -1.521900E-09 |
| 20 | 0 | -9.206700E-04 | -1.543700E-05 | -3.500800E-06 | 3.004000E-07 |
| 25 | 0 | -0.001232 | 5.269100E-05 | -2.269600E-06 | 4.751500E-08 |

| term | surface 2 | surface 7 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | 3.387900E-04 | C4 |
| x^0 y^2 | 2.999800E-04 | C6 |
| x^2 y^1 | -7.583700E-05 | C8 |
| x^0 y^3 | -7.860000E-05 | C10 |
| x^4 y^0 | -3.553900E-05 | C11 |
| x^2 y^2 | -9.129400E-05 | C13 |
| x^0 y^4 | -3.974000E-05 | C15 |
| x^4 y^1 |  | C17 |
| x^2 y^3 |  | C19 |
| x^0 y^5 |  | C21 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 6 | 0 | y6 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -y6 | 0 | 0 | 0 | tilts first |
| 9 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 23 | 0 | -0.141 | 0 | 0 | 0 | decenter first |
| 26 | 0 | 0.141 | 0 | 0 | 0 | decenter first |
| 29 | 0 | 0 | 1.324 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.42 | mm | 0.06 | printed | embodiment 5 in text.md |
| f_3 | focal length (absolute value) | position 3 | 13.16 | mm | 0.08 | printed | embodiment 5 in text.md |
| f_G2 | focal length of the group from surface 14 to 20 (absolute value) | alone in air | 11.93 | mm | 0.05 | printed | table of the conditions in text.md |

## Printed but not compared

- The shapes of the mirror at the limits of its travel (far point margin and near point margin),
  given for the autofocus.
- The values of the conditions.
- The curves of the aberrations in the drawings.

## Notes

- Positions 1 to 3: wide end, middle and long end with the object far away. Positions 4 to 6: the
  same with the object 300 mm away. The patent does not say from where this distance counts;
  surface 1 is taken.
- Aperture: the patent prints the F-number of the two ends only.
- Field: the patent does not give the size of the picture for this lens.
- Signs: the patent does not say clearly which way the angles and shifts count after the mirror.
  All combinations were tried with rays in embodiment 1. This one is the sharpest, and it is as
  sharp in the other embodiments.
- C10 of the mirror at position 6: the text prints +0.1165 x 10^-4; with the minus sign the light
  is sharp (0.002 instead of 0.02 mm). C15 at position 5: the text prints -0.2189 x 10^-6; with
  10^-5 it is sharp (0.0016 instead of 0.0033 mm, and 0.002 instead of 0.0075 mm away from the
  middle).
- Check: rays were traced through this lens at every position with the full aperture. In the
  middle of the picture they meet within 0.0012, 0.0020, 0.0029, 0.0013, 0.0016, 0.0022 mm, root
  mean square, and at points about 1.4 mm to the side and 1 mm up and down within 0.0016, 0.0021,
  0.0026, 0.0024, 0.0027, 0.0030 mm. The middle position was taken with an F-number between the
  two ends.
