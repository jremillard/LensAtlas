# Zoom projector lens that throws the picture upwards at 31 degrees without distortion

- lens: US6450648B1/embodiment-2
- source: US6450648B1
- example: Embodiment 2
- type: projection
- elements: 7
- surfaces: sphere, even asphere, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a projector that stands below the screen. The picture goes upwards at 31 degrees
and is still square and sharp, because its lenses are shifted and turned against each other. To
zoom, six groups and the stop move along paths of their own, and most of them also turn. The
screen and the display stay in their places. The patent evaluates it backwards, from the screen to
the display, and so does this file. By Minolta, from the patent "Oblique projection optical
system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (XDE, YDE, ZDE) and the tilt ADE of the groups in the axes of its
  surface S1, or of the first surface of the same group, with the light coming in along Z. It
  counts tilts counterclockwise. The shifts, tilts and distances here were calculated from these
  numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): a point of the screen, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1004.59 from surface 1.
- Stop: surface 10, diameter 16.89.
- Aperture: 16.89 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, -580), (0, -180), (0, -980), (400, -580), (400,
  -180), (400, -980).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 24, plane.

| position | magnification | half field x (mm) | half field y (mm) | y2 | a2 | d1 | y6 | a6 | d5 | y9 | a9 | d8 | y11 | a11 | d10 | y14 | a14 | d13 | y17 | a17 | d16 | y20 | a20 | d19 | y23 | a23 | d22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.035 | 400 | 400 | -10.5732877 | -21.791 | -98.3254715 | -23.3187801 | -13.898 | 65.1052979 | 0.6395262 | 0.25 | 14.4450053 | -4.083 | 3.626 | 1.992 | -8.5464738 | 12.183 | 0.2890933 | 14.6744251 | -5.533 | -1.232016 | 41.2838821 | 38.18 | 9.9386652 | -25.159772 | -5.779 | 63.4692673 |
| 2 | -0.045 | 311.1 | 311.1 | -16.5080471 | -26.859 | -90.3887763 | -21.195363 | -2.159 | 41.2992781 | 2.4670676 | -6.421 | 17.4183334 | -4.04 | 10.484 | 2.911 | -6.8287571 | 10.331 | 1.0352801 | 12.9416725 | -5.655 | -0.1686958 | 39.1616334 | 37.458 | 14.5635838 | -13.4763256 | -9.941 | 63.0094916 |
| 3 | -0.055 | 254.5 | 254.5 | -23.2018475 | -33.854 | -83.9987787 | -21.0893636 | 8.503 | 21.0897183 | 6.5547209 | -10.088 | 21.7355186 | -4.553 | 13.653 | 1.774 | -4.4783639 | 8.658 | 1.8430563 | 11.6078927 | -4.552 | 0.4899727 | 38.1997602 | 36.973 | 19.6864379 | -4.9629542 | -12.055 | 62.1371595 |

Position 1 is the wide end, 3 the telephoto end. A y with a number is the decenter y of that
coordinate break, an a with a number its tilt about x in deg, a d with a number the thickness of
that surface. The fields of the other positions are made in the same way from their half fields,
around the middle of the screen at y = -580.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | d1 | air | plane parallel to the screen, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | 140.313 | 15.734 | 1.6518 / 56.994 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | 40.94 | d5 | air | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | 61.067 | 8.125 | 1.7678 / 29.478 | surface 4 in the patent |
| 8 | sphere | -381.229 | d8 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | d10 | air | stop, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | even asphere | -34.362 | 3.5 | 1.847 / 23.8 | surface 7 in the patent |
| 13 | sphere | 89.489 | d13 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -152.436 | 11.034 | 1.75 / 50 | surface 9 in the patent |
| 16 | sphere | -37.831 | d16 | air | surface 10 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | 217.781 | 8.222 | 1.4941 / 69.614 | surface 11 in the patent |
| 19 | sphere | -36.229 | d19 | air | surface 12 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | even asphere | 53.393 | 10.587 | 1.7393 / 50.597 | surface 13 in the patent |
| 22 | even asphere | 53.892 | d22 | air | surface 14 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.936250E-06 | -5.526910E-10 | 1.417910E-13 | -1.666690E-17 |
| 5 | 0 | 3.108660E-06 | 8.068270E-11 | -1.838410E-13 | 5.475110E-16 |
| 7 | 0 | -5.020560E-08 | -1.465040E-09 | 2.940270E-12 | -2.153530E-15 |
| 12 | 0 | -1.395570E-06 | -7.949550E-09 | 1.132890E-10 | -2.963430E-13 |
| 21 | 0 | 2.058700E-06 | -9.672010E-10 | 1.537730E-13 | 4.942100E-17 |
| 22 | 0 | 2.548740E-06 | -3.071730E-09 | 1.535870E-12 | -3.234400E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | y2 | a2 | 0 | 0 | decenter first |
| 4 | 0 | -0.48 | 5.439 | 0 | 0 | decenter first |
| 6 | 0 | y6 | a6 | 0 | 0 | decenter first |
| 9 | 0 | y9 | a9 | 0 | 0 | decenter first |
| 11 | 0 | y11 | a11 | 0 | 0 | decenter first |
| 14 | 0 | y14 | a14 | 0 | 0 | decenter first |
| 17 | 0 | y17 | a17 | 0 | 0 | decenter first |
| 20 | 0 | y20 | a20 | 0 | 0 | decenter first |
| 23 | 0 | y23 | a23 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beta_1 | size of the picture on the display divided by the size on the screen, along x, for a small piece in the middle | position 1, middle of the screen | -0.035 |  | 0.0006 | printed | head of the table of Embodiment 2 |
| theta_o | angle between the ray through the middle of the stop and the normal of the screen | position 1, middle of the screen | 30.74 | deg | 0.05 | printed | table of the conditions, (2) |
| beta_2 | size of the picture on the display divided by the size on the screen, along x, for a small piece in the middle | position 2, middle of the screen | -0.045 |  | 0.0006 | printed | head of the table of Embodiment 2 |
| beta_3 | size of the picture on the display divided by the size on the screen, along x, for a small piece in the middle | position 3, middle of the screen | -0.055 |  | 0.0006 | printed | head of the table of Embodiment 2 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- Printed YDE of surface 13 at the wide end: 25.979. Used: 35.979. With the printed number the
  picture is blurred by 1 mm and its middle lies at y = 25.1 mm on the display, with the changed
  one it is sharp to 0.07 mm and the middle lies at 28.65 mm, as in the other positions.
- Printed ZDE of surface 9 at the telephoto end: -1.661. Used: -11.661. With the printed number
  the picture is blurred by 10 mm, with the changed one it is sharp to 0.06 mm and its middle lies
  at the same place as in the other positions.
- The patent does not print the size of the picture as a number. The points of the field here were
  calculated: half of a display of 28 x 28 mm divided by the printed magnification.
- Embodiment 1 of the patent has blurred pictures with the printed numbers. More than one of its
  numbers seems to be wrong, so it was left out.
- The middle of the screen lies at y = -580 mm in the axes of surface 1, because the screen is
  tilted by 30 degrees against the plane S1 of the patent.
- Check, position 1: light from each of the listed points that fills the stop meets on the image
  within 0.037 to 0.074 mm (rms diameter).
- Check, position 2: light from each of the listed points that fills the stop meets on the image
  within 0.025 to 0.049 mm (rms diameter).
- Check, position 3: light from each of the listed points that fills the stop meets on the image
  within 0.033 to 0.065 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
