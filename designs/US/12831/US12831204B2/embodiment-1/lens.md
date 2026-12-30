# Projection zoom lens with a movable freeform plate for tilted screens

- lens: US12831204B2/embodiment-1
- source: US12831204B2
- example: Numerical example 1, tables 1 to 4 in text.md
- type: projection lens with freeform plate
- elements: 18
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
- Stop: surface 29.
- F-number: not given in the text. No expected value depends on it. Use F/4.2 for drawings.
- Field: object heights up to 16.6.
- Image: the screen, plane.

| position | screen tilt (deg) | d2 | d20 | d33 | d41 | y3 | tilt46 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 12.173 | 2 | 50.731 | 2 | 6.507 | 0 |
| 2 | 10 | 12.171 | 2 | 50.731 | 2 | 3.698 | -10 |
| 3 | 20 | 12.197 | 2 | 50.731 | 2 | -20.691 | -20 |
| 4 | 30 | 12.2 | 2 | 50.731 | 2 | -27.449 | -30 |
| 5 | 40 | 12.196 | 2 | 50.731 | 2 | -32.363 | -40 |
| 6 | 0 | 15.475 | 18.92 | 2 | 30.512 | 5.462 | 0 |
| 7 | 10 | 15.482 | 18.92 | 2 | 30.512 | -8.748 | -10 |
| 8 | 20 | 15.498 | 18.92 | 2 | 30.512 | -24.349 | -20 |
| 9 | 30 | 15.494 | 18.92 | 2 | 30.512 | -32.094 | -30 |
| 10 | 40 | 15.472 | 18.92 | 2 | 30.512 | -36.776 | -40 |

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
| 10 | coordinate break |  | 12.579 |  |  |
| 11 | sphere | 82.818 | 11.573 | 1.4586 / 90.19 |  |
| 12 | sphere | -113.311 | 0.2 | air |  |
| 13 | sphere | 83.242 | 2.2 | 1.57501 / 41.5 |  |
| 14 | sphere | 56.566 | 4.641 | air |  |
| 15 | sphere | 137.339 | 6.149 | 1.4586 / 90.19 |  |
| 16 | sphere | -215.624 | 4.489 | air |  |
| 17 | sphere | -64.993 | 2.2 | 1.56732 / 42.82 |  |
| 18 | sphere | 245.672 | 1.008 | air |  |
| 19 | sphere | 244.929 | 6.695 | 1.4586 / 90.19 |  |
| 20 | sphere | -108.82 | d20 | air |  |
| 21 | sphere | 79.708 | 2.2 | 1.62041 / 60.34 |  |
| 22 | sphere | 55.555 | 2.001 | air |  |
| 23 | sphere | 74.458 | 6.144 | 1.4586 / 90.19 |  |
| 24 | sphere | -1268.66 | 20.208 | air |  |
| 25 | sphere | 47.865 | 7.423 | 1.4586 / 90.19 |  |
| 26 | sphere | -1412.711 | 0.2 | air |  |
| 27 | sphere | 110.804 | 2 | 1.5168 / 64.2 |  |
| 28 | sphere | 40.622 | 31.854 | air |  |
| 29 | sphere | infinity | 38.847 | air | stop |
| 30 | sphere | 282.625 | 4.348 | 1.738 / 32.33 |  |
| 31 | sphere | -138.493 | 17.514 | air |  |
| 32 | sphere | -74.341 | 2 | 1.5168 / 64.2 |  |
| 33 | sphere | 415.087 | d33 | air |  |
| 34 | sphere | 124.396 | 11.376 | 1.53172 / 48.84 |  |
| 35 | sphere | -68.559 | 0.2 | air |  |
| 36 | sphere | -158.53 | 2.2 | 1.497 / 81.61 |  |
| 37 | sphere | 129.073 | 12.512 | air |  |
| 38 | sphere | -43.724 | 2.2 | 1.497 / 81.61 |  |
| 39 | sphere | 241.157 | 12.34 | air |  |
| 40 | sphere | -51.283 | 2.8 | 1.62041 / 60.34 |  |
| 41 | sphere | -113.926 | d41 | air |  |
| 42 | sphere | 1296.534 | 17.013 | 1.8042 / 46.5 |  |
| 43 | sphere | -83.432 | 10.236 | air |  |
| 44 | sphere | -77.676 | 3.5 | 1.80518 / 25.46 |  |
| 45 | sphere | -221.664 | 6000 | air |  |
| 46 | coordinate break |  | 0 |  |  |
| 47 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 8 |
|---|---|---|
| K | 0 | 0 |
| x^0 y^1 | -0.2392 | -0.29772 |
| x^0 y^2 | -0.0065539 | -0.004123 |
| x^0 y^3 | 7.4837E-05 | 1.1277E-05 |
| x^0 y^4 | -8.3293E-07 | 6.7572E-08 |
| x^0 y^5 | 2.4519E-09 | -1.5862E-09 |
| x^0 y^6 | 3.2063E-11 | -1.77E-11 |
| x^0 y^7 | -2.9204E-13 | 1.9041E-13 |
| x^0 y^8 | -2.2614E-15 | 1.8992E-15 |
| x^0 y^9 | 4.5711E-17 | -2.5604E-17 |
| x^0 y^10 | -2.1268E-19 | 5.3218E-20 |
| x^2 y^0 | -0.0027858 | -0.002407 |
| x^2 y^1 | 1.2425E-06 | -2.4388E-05 |
| x^2 y^2 | -5.6068E-07 | 3.4016E-07 |
| x^2 y^3 | 1.1148E-08 | 1.3511E-09 |
| x^2 y^4 | 3.963E-11 | -5.2052E-11 |
| x^2 y^5 | -2.6321E-12 | -5.5361E-13 |
| x^2 y^6 | -7.1925E-15 | 2.4882E-15 |
| x^2 y^7 | 5.0493E-16 | 1.5482E-16 |
| x^2 y^8 | -2.9279E-18 | -1.2037E-18 |
| x^4 y^0 | -8.654E-07 | -1.0775E-06 |
| x^4 y^1 | 2.6932E-08 | 7.1741E-08 |
| x^4 y^2 | 7.9742E-10 | -1.7944E-09 |
| x^4 y^3 | -3.9488E-11 | 2.6516E-11 |
| x^4 y^4 | 4.9858E-13 | -3.3248E-13 |
| x^4 y^5 | -1.821E-15 | 3.161E-15 |
| x^4 y^6 | -2.6553E-18 | -1.354E-17 |
| x^6 y^0 | 9.0652E-11 | -1.498E-10 |
| x^6 y^1 | -4.2597E-11 | -1.9118E-11 |
| x^6 y^2 | 9.8197E-13 | 4.0243E-13 |
| x^6 y^3 | -8.5242E-15 | -2.659E-15 |
| x^6 y^4 | 2.0871E-17 | 4.3638E-19 |
| x^8 y^0 | 1.6808E-12 | 1.2816E-12 |
| x^8 y^1 | -1.6712E-14 | -1.2064E-14 |
| x^8 y^2 | 1.2852E-16 | 9.4718E-17 |
| x^10 y^0 | -1.0392E-15 | -7.6646E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | y3 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -60.04 | 29.8 | 0 | 0 | decenter first |
| 6 | 0 | 60.04 | -29.8 | 0 | 0 | tilts first |
| 7 | 0 | -59.67 | 29.8 | 0 | 0 | decenter first |
| 9 | 0 | 59.67 | -29.8 | 0 | 0 | tilts first |
| 10 | 0 | -y3 | 0 | 0 | 0 | decenter first |
| 46 | 0 | 0 | tilt46 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| screen | distance of the sharpest picture from the last lens face | position 1, middle of the display, beam with a numerical aperture of 0.12 | 6000 | mm | 530 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the F-number above is the one at the display, numerical aperture 0.12.
- Field: points of the display up to 12.96 mm in height (y) and 10.368 mm across (x).
- Misprint corrected: the radius of the last lens face (patent surface 42) is printed -21.664 and
  taken as -221.664. As printed no ray leaves the lens; with the lost digit the beams meet within
  0.2 mm at 6000 mm.
- Positions 1 to 5 are the wide end with the screen tilted by 0, 10, 20, 30 and 40 degrees,
  positions 6 to 10 the tele end with the same tilts. The plate is shifted across the axis (y3) to
  match the tilt.
- The patent numbers its surfaces without the coordinate breaks. Patent surfaces 4 and 5 are the
  faces of the plate, here surfaces 5 and 8; patent surface 8 is here surface 11.
- The senses of the angles are not told. All choices were tried; only one gives sharp beams, and it
  does so in all three embodiments and at all tilts.
- Beams with a numerical aperture of 0.12 from five points of the display (0 and 12.96 in height, 0
  and 10.368 across) meet on the screen within 0.2, 0.2, 0.4, 0.7, 1.4, 0.2, 0.2, 0.5, 1.1, 1.9 mm
  (rms, worst point, positions 1 to 10) at 6000 mm distance. At large tilts most of this is a small
  common shift of the focus, as from the rounding of the angles to 0.1 degree.
- Tables 16 and 17 (local powers and angles of the plate) were compared and did not follow from the
  formulas in the text; the reason is not known.
- The table was read by an AI from the text of the patent and traced before it was taken.
