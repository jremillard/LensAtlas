# US6626541B2, embodiment 2: free-form mirrors for a slanted screen

- lens: US6626541B2/embodiment-2
- source: US6626541B2
- example: Embodiment 2, in text.md
- type: projection
- elements: 7
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A glass block for combining the colors and seven mirrors, most of them free-form, throw the
picture of a small panel (12.82 mm x 22.8 mm) onto a 60 inch screen that is turned by 42 degrees
to the light. The stop is on one of the mirrors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle in the plane of the drawing. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the coefficient of x^m y^n as Cmn; the surfaces have no
  base curve (radius infinity).
- Index numbers are at the d line. The patent prints the Abbe number of these materials as 0, so
  it is not known; 0 is written here.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 8, an ellipse with the axes 10 mm and 8 mm.
- Numerical aperture at the object 0.14.
- Fields, object height in mm as (x, y): (0, 0), (0, 6.41), (0, -6.41), (11.4, 0), (11.4, 6.41),
  (11.4, -6.41).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 40 | 1.51633 / 0 | surface 1 in the patent |
| 2 | sphere | infinity | 94.44 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -56.5913421 | mirror | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 14.1426511 | mirror | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | 66.0546629 | air | stop, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | -52.3373044 | mirror | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 51.4181844 | mirror | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -97.8021455 | mirror | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 891.3216554 | mirror | surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 10 | surface 12 | surface 14 | surface 16 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.00458807 | -0.00541577 | 4.210140E-04 | 0.00206883 | 0.00100819 | 0.00517427 |
| x^0 y^2 | -0.00344101 | -0.00177378 | -4.068420E-04 | 0.00120784 | 0.00270769 | 0.00362336 |
| x^2 y^1 | 2.780300E-06 | 7.405620E-05 | 5.339470E-05 | 4.445110E-05 | 3.165370E-05 | -2.140690E-05 |
| x^0 y^3 | 3.004400E-07 | 5.417080E-06 | -1.713570E-05 | -1.405330E-05 | 5.689010E-06 | -1.389730E-05 |
| x^4 y^0 | -1.124970E-07 | -3.390880E-07 | 5.800840E-07 | 1.847530E-07 | 4.003540E-08 | -4.610860E-08 |
| x^2 y^2 | -1.742210E-07 | -8.518540E-07 | -1.238990E-07 | -1.753040E-09 | -9.163860E-08 | 1.656340E-07 |
| x^0 y^4 | -7.017560E-08 | -1.764940E-07 | 1.450620E-07 | 1.420420E-07 | 4.865350E-07 | 1.476780E-07 |
| x^4 y^1 | 3.120820E-10 | 1.576160E-08 | 1.256800E-08 | 2.538950E-10 | 1.457720E-09 | 3.875840E-10 |
| x^2 y^3 | 8.120980E-11 | 1.399480E-08 | 6.970380E-09 | 1.468710E-09 | -6.832780E-10 | -7.541440E-10 |
| x^0 y^5 | -1.272940E-10 | 1.369360E-09 | -5.712520E-10 | 9.012180E-10 | -1.211930E-09 | -1.054170E-09 |
| x^6 y^0 | -7.143300E-12 | 5.170600E-11 | 8.970510E-11 | -4.305850E-12 | -7.035920E-13 | 7.769950E-12 |
| x^4 y^2 | -1.445440E-11 | -3.226760E-10 | 2.252700E-10 | -1.825990E-12 | -9.345730E-11 | -1.004830E-12 |
| x^2 y^4 | -1.104770E-11 | -1.039510E-10 | 3.167510E-12 | -8.798490E-12 | -1.361310E-10 | 5.183520E-12 |
| x^0 y^6 | -3.836150E-12 | -1.311530E-11 | 6.895210E-13 | -4.313660E-12 | 5.478070E-12 | 5.563470E-12 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -24.1 | 0 | 0 | decenter first |
| 5 | 0 | -25.318981 | 20.9 | 0 | 0 | decenter first |
| 7 | 0 | -14.141514 | 45 | 0 | 0 | decenter first |
| 9 | 0 | -0.0032494 | -36.37 | 0 | 0 | decenter first |
| 11 | 0 | -38.5456284 | -3.89 | 0 | 0 | decenter first |
| 13 | 0 | -32.7299667 | 2.48 | 0 | 0 | decenter first |
| 15 | 0 | -56.4653136 | -9.5 | 0 | 0 | decenter first |
| 17 | 0 | -333.0116906 | -21.51 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length | x direction | -15.25 | mm | 0.061 | printed | text, f1(90) and f1(0) |
| fy | focal length | y direction | -19.81 | mm | 0.079 | printed | text, f1(90) and f1(0) |
| hx | image height in x | object height x = 11.4 mm | 664 | mm | 2 | printed | text, size of the screen |
| hy | image height in y | object height y = 6.41 mm | 373.5 | mm | 2 | printed | text, size of the screen |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent does not print the distance of the panel. The picture is sharp and has the printed
  size with the panel right at the front of the glass block, so the distance is set to 0.
- The patent does not say which axis of the stop is the longer one. The aperture here is the
  printed numerical aperture on the side of the panel.
- The focal lengths are those of a thin bundle around the middle ray, in the two directions. The
  minus sign is the patent's: there is one intermediate image.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
