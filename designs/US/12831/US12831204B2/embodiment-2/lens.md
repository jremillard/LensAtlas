# Projection zoom lens with a movable freeform plate for tilted screens

- lens: US12831204B2/embodiment-2
- source: US12831204B2
- example: Numerical example 2, tables 5 to 8 in text.md
- type: projection lens with freeform plate
- elements: 17
- surfaces: sphere, freeform XY polynomial, tilted and decentered
- materials: model glass
- configurations: 10
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens for a projector whose screen may be tilted by up to 40 degrees. A plate with two freeform
faces between the prism and the lens is shifted across the axis and keeps the whole tilted picture
sharp. By Panasonic Intellectual Property Management Co., Ltd., from the patent "Optical system,
image projection apparatus, and imaging apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- XY polynomial: the sum of the coefficients times x^i y^j. The plate has no other curvature.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x ("tilts first": the reverse). A positive tilt about x turns the z axis towards -y. Its
  thickness follows the new z axis.

## System

- Object at a distance of 3 from surface 1.
- Stop: surface 27.
- F-number: not given in the text. No expected value depends on it. Use F/4.2 for drawings.
- Field: object heights up to 16.6.
- Image: the screen, plane.

| position | screen tilt (deg) | d2 | d27 | d37 | y3 | tilt44 |
|---|---|---|---|---|---|---|
| 1 | 0 | 6.581 | 41.653 | 2 | 61.878 | 0 |
| 2 | 10 | 6.577 | 41.653 | 2 | 51.911 | -10 |
| 3 | 20 | 6.56 | 41.653 | 2 | 43.273 | -20 |
| 4 | 30 | 6.529 | 41.653 | 2 | 35.702 | -30 |
| 5 | 40 | 6.472 | 41.653 | 2 | 30.435 | -40 |
| 6 | 0 | 12.77 | 3.594 | 40.06 | 62.311 | 0 |
| 7 | 10 | 12.753 | 3.594 | 40.06 | 49.669 | -10 |
| 8 | 20 | 12.685 | 3.594 | 40.06 | 40.71 | -20 |
| 9 | 30 | 12.561 | 3.594 | 40.06 | 33.591 | -30 |
| 10 | 40 | 12.374 | 3.594 | 40.06 | 28.313 | -40 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 85 | 1.5168 / 64.2 | prism in front of the display |
| 2 | sphere | infinity | d2 | air | prism, rear face |
| 3 | coordinate break |  | 0 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | 1.5168 / 64.17 | tilt correction plate, front face |
| 6 | coordinate break |  | 5 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | air | tilt correction plate, rear face |
| 9 | coordinate break |  | 0 |  |  |
| 10 | coordinate break |  | 17.623 |  |  |
| 11 | sphere | 1121.337 | 11 | 1.59282 / 68.62 |  |
| 12 | sphere | -89.07 | 0.2 | air |  |
| 13 | sphere | 62.685 | 14.011 | 1.497 / 81.61 |  |
| 14 | sphere | -85.735 | 1.785 | air |  |
| 15 | sphere | -74.168 | 2.2 | 1.51823 / 58.9 |  |
| 16 | sphere | 42.783 | 13.651 | air |  |
| 17 | sphere | 100.062 | 7.589 | 1.59282 / 68.62 |  |
| 18 | sphere | -129.539 | 3.153 | air |  |
| 19 | sphere | -63.078 | 2.2 | 1.7433 / 49.22 |  |
| 20 | sphere | 283.806 | 11.379 | air |  |
| 21 | sphere | 192.592 | 11.197 | 1.497 / 81.61 |  |
| 22 | sphere | -55.83 | 28.563 | air |  |
| 23 | sphere | 142.787 | 2.2 | 1.673 / 38.26 |  |
| 24 | sphere | 81.771 | 2.143 | air |  |
| 25 | sphere | 164.761 | 9.015 | 1.59282 / 68.62 |  |
| 26 | sphere | -173.671 | 14.653 | air |  |
| 27 | sphere | infinity | d27 | air | stop |
| 28 | sphere | -1528.618 | 4.238 | 1.618 / 63.39 |  |
| 29 | sphere | -105.129 | 3.76 | air |  |
| 30 | sphere | -817.55 | 2 | 1.48749 / 70.44 |  |
| 31 | sphere | 82.21 | 5.236 | air |  |
| 32 | sphere | -55.869 | 2 | 1.48749 / 70.44 |  |
| 33 | sphere | 107.028 | 4.916 | air |  |
| 34 | sphere | -54.881 | 2 | 1.48749 / 70.44 |  |
| 35 | sphere | -1940.948 | 14.162 | air |  |
| 36 | sphere | -2732.8 | 5.842 | 1.5927 / 35.45 |  |
| 37 | sphere | -93.947 | d37 | air |  |
| 38 | sphere | 600.232 | 9.841 | 1.497 / 81.61 |  |
| 39 | sphere | -91.868 | 0.2 | air |  |
| 40 | sphere | -4062.455 | 4.441 | 1.497 / 81.61 |  |
| 41 | sphere | -239.975 | 4.191 | air |  |
| 42 | sphere | -101.549 | 2.9 | 1.5927 / 35.45 |  |
| 43 | sphere | -287.649 | 9000 | air |  |
| 44 | coordinate break |  | 0 |  |  |
| 45 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 8 |
|---|---|---|
| K | 0 | 0 |
| x^0 y^1 | 0.011858 | 0.031412 |
| x^0 y^2 | -0.0052481 | -0.0043899 |
| x^0 y^3 | 3.1906E-05 | 7.9932E-06 |
| x^0 y^4 | -4.3591E-07 | 1.1203E-08 |
| x^0 y^5 | 1.8453E-09 | -1.075E-09 |
| x^0 y^6 | 1.3059E-11 | -3.4557E-12 |
| x^0 y^7 | -2.02E-13 | 7.7328E-14 |
| x^0 y^8 | -1.5084E-15 | 4.2908E-16 |
| x^0 y^9 | 3.4214E-17 | -9.9185E-18 |
| x^0 y^10 | -1.8531E-19 | 2.2901E-20 |
| x^2 y^0 | -0.0042936 | -0.003951 |
| x^2 y^1 | 6.9789E-06 | 2.5508E-06 |
| x^2 y^2 | -1.159E-07 | -2.7581E-08 |
| x^2 y^3 | -2.2966E-09 | -1.7237E-10 |
| x^2 y^4 | 2.7853E-11 | -3.0281E-11 |
| x^2 y^5 | -2.0439E-13 | -1.6331E-15 |
| x^2 y^6 | -1.0709E-14 | 4.3615E-15 |
| x^2 y^7 | 2.0639E-16 | -3.174E-17 |
| x^2 y^8 | -1.2394E-18 | -2.8035E-20 |
| x^4 y^0 | -2.7886E-07 | -2.1451E-07 |
| x^4 y^1 | 4.8317E-09 | 2.9401E-09 |
| x^4 y^2 | -5.4838E-11 | -1.4496E-11 |
| x^4 y^3 | 1.4103E-12 | -2.8357E-13 |
| x^4 y^4 | -3.6829E-14 | 1.4334E-14 |
| x^4 y^5 | 5.3898E-16 | -1.6075E-16 |
| x^4 y^6 | -4.0429E-18 | 2.1719E-20 |
| x^6 y^0 | 8.0359E-10 | 4.8021E-10 |
| x^6 y^1 | -3.2602E-11 | -1.1218E-11 |
| x^6 y^2 | 5.1961E-13 | 1.3141E-14 |
| x^6 y^3 | -7.2E-15 | -7.7184E-16 |
| x^6 y^4 | 5.132E-17 | 1.4787E-17 |
| x^8 y^0 | -1.1317E-12 | -8.5778E-13 |
| x^8 y^1 | 3.4976E-14 | 2.5917E-14 |
| x^8 y^2 | -2.7984E-16 | -1.8927E-16 |
| x^10 y^0 | 2.8677E-16 | 1.2631E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | y3 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -105.973 | 21.8 | 0 | 0 | decenter first |
| 6 | 0 | 105.973 | -21.8 | 0 | 0 | tilts first |
| 7 | 0 | -112.156 | 21.8 | 0 | 0 | decenter first |
| 9 | 0 | 112.156 | -21.8 | 0 | 0 | tilts first |
| 10 | 0 | -y3 | 0 | 0 | 0 | decenter first |
| 44 | 0 | 0 | tilt44 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| screen | distance of the sharpest picture from the last lens face | position 1, middle of the display, beam with a numerical aperture of 0.12 | 9000 | mm | 60 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the F-number above is the one at the display, numerical aperture 0.12.
- Field: points of the display up to 12.96 mm in height (y) and 10.368 mm across (x).
- Positions 1 to 5 are the wide end with the screen tilted by 0, 10, 20, 30 and 40 degrees,
  positions 6 to 10 the tele end with the same tilts. The plate is shifted across the axis (y3) to
  match the tilt.
- The patent numbers its surfaces without the coordinate breaks. Patent surfaces 4 and 5 are the
  faces of the plate, here surfaces 5 and 8; patent surface 8 is here surface 11.
- The senses of the angles are not told. All choices were tried; only one gives sharp beams, and it
  does so in all three embodiments and at all tilts.
- Beams with a numerical aperture of 0.12 from five points of the display (0 and 12.96 in height, 0
  and 10.368 across) meet on the screen within 0.2, 0.3, 0.6, 1.3, 2.3, 0.1, 0.2, 0.8, 1.9, 3.5 mm
  (rms, worst point, positions 1 to 10) at 9000 mm distance. At large tilts most of this is a small
  common shift of the focus, as from the rounding of the angles to 0.1 degree.
- Tables 16 and 17 (local powers and angles of the plate) were compared and did not follow from the
  formulas in the text; the reason is not known.
- The table was read by an AI from the text of the patent and traced before it was taken.
