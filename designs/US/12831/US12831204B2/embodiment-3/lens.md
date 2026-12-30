# Projection zoom lens with a movable freeform plate for tilted screens

- lens: US12831204B2/embodiment-3
- source: US12831204B2
- example: Numerical example 3, tables 9 to 12 in text.md
- type: projection lens with freeform plate
- elements: 19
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

| position | screen tilt (deg) | d2 | d27 | d33 | d47 | y3 | tilt48 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 18.501 | 2 | 107.385 | 4002.41 | 71.346 | 0 |
| 2 | 10 | 18.505 | 2 | 107.385 | 4002.41 | 64.259 | -10 |
| 3 | 20 | 18.522 | 2 | 107.385 | 4002.41 | 51.563 | -20 |
| 4 | 30 | 18.534 | 2 | 107.385 | 4002.41 | 43.995 | -30 |
| 5 | 40 | 18.528 | 2 | 107.385 | 4002.41 | 41.211 | -40 |
| 6 | 0 | 25.066 | 60.076 | 26.675 | 4018.537 | 74.845 | 0 |
| 7 | 10 | 25.069 | 60.076 | 26.675 | 4018.537 | 64.025 | -10 |
| 8 | 20 | 25.078 | 60.076 | 26.675 | 4018.537 | 54.839 | -20 |
| 9 | 30 | 25.078 | 60.076 | 26.675 | 4018.537 | 48.996 | -30 |
| 10 | 40 | 25.059 | 60.076 | 26.675 | 4018.537 | 46.666 | -40 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 85 | 1.5168 / 64.2 | prism in front of the display |
| 2 | sphere | infinity | d2 | air | prism, rear face |
| 3 | coordinate break |  | 0 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 0 | 1.5168 / 64.17 | tilt correction plate, front face |
| 6 | coordinate break |  | 4.41 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0 | air | tilt correction plate, rear face |
| 9 | coordinate break |  | 0 |  |  |
| 10 | coordinate break |  | 6.754 |  |  |
| 11 | sphere | 123.141 | 9.544 | 1.4586 / 90.19 |  |
| 12 | sphere | -100.827 | 0.2 | air |  |
| 13 | sphere | 130.871 | 2.2 | 1.738 / 32.33 |  |
| 14 | sphere | 65.972 | 1.494 | air |  |
| 15 | sphere | 78.906 | 11.038 | 1.437 / 95.1 |  |
| 16 | sphere | -89.187 | 1.546 | air |  |
| 17 | sphere | -71.202 | 2.2 | 1.83481 / 42.74 |  |
| 18 | sphere | 214.05 | 0.713 | air |  |
| 19 | sphere | 134.62 | 9.14 | 1.4586 / 90.19 |  |
| 20 | sphere | -89.943 | 2.472 | air |  |
| 21 | sphere | 121.751 | 5.125 | 1.5927 / 35.45 |  |
| 22 | sphere | -1006.824 | 66.071 | air |  |
| 23 | sphere | 169.815 | 4.223 | 1.5927 / 35.45 |  |
| 24 | sphere | -125.796 | 2.441 | air |  |
| 25 | sphere | -93.68 | 2 | 1.48749 / 70.24 |  |
| 26 | sphere | 76.875 | 2.616 | air |  |
| 27 | sphere | infinity | d27 | air | stop |
| 28 | sphere | 182.876 | 6.517 | 1.497 / 81.61 |  |
| 29 | sphere | -79.877 | 0.715 | air |  |
| 30 | sphere | -79.818 | 2.2 | 1.57501 / 41.5 |  |
| 31 | sphere | -249.776 | 36.177 | air |  |
| 32 | sphere | 2909.847 | 2.005 | 1.497 / 81.61 |  |
| 33 | sphere | infinity | d33 | air |  |
| 34 | sphere | 61.009 | 19.138 | 1.5168 / 64.2 |  |
| 35 | sphere | -172.835 | 7.835 | air |  |
| 36 | sphere | -233.867 | 2.5 | 1.497 / 81.61 |  |
| 37 | sphere | 54.925 | 17.78 | air |  |
| 38 | sphere | -60.386 | 2.5 | 1.497 / 81.61 |  |
| 39 | sphere | -2965.02 | 13.275 | air |  |
| 40 | sphere | -47.962 | 2.8 | 1.72916 / 54.67 |  |
| 41 | sphere | -140.73 | 0.2 | air |  |
| 42 | sphere | -546.604 | 6.452 | 1.80518 / 25.46 |  |
| 43 | sphere | -157.108 | 0.2 | air |  |
| 44 | sphere | 2144.498 | 7.023 | 1.80518 / 25.46 |  |
| 45 | sphere | -181.973 | 17.865 | air |  |
| 46 | sphere | -58.044 | 3.5 | 1.80809 / 22.76 |  |
| 47 | sphere | -115.225 | d47 | air |  |
| 48 | coordinate break |  | 0 |  |  |
| 49 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 8 |
|---|---|---|
| K | 0 | 0 |
| x^0 y^1 | 0.9039 | 0.92029 |
| x^0 y^2 | -0.0064193 | -0.0061277 |
| x^0 y^3 | 2.5021E-05 | 2.4638E-05 |
| x^0 y^4 | -4.1535E-07 | -3.7836E-07 |
| x^0 y^5 | -1.0413E-08 | -1.0145E-08 |
| x^0 y^6 | -9.2036E-10 | -8.3135E-10 |
| x^0 y^7 | 2.7956E-12 | 3.6641E-12 |
| x^0 y^8 | 1.1673E-12 | 1.0703E-12 |
| x^0 y^9 | 3.4308E-14 | 3.0222E-14 |
| x^0 y^10 | 3.0517E-16 | 2.6406E-16 |
| x^2 y^0 | -0.0037865 | -0.0035802 |
| x^2 y^1 | 1.4154E-05 | 1.3815E-05 |
| x^2 y^2 | -5.8535E-07 | -5.1931E-07 |
| x^2 y^3 | -1.6321E-08 | -1.4947E-08 |
| x^2 y^4 | -4.9454E-10 | -4.2975E-10 |
| x^2 y^5 | 5.438E-11 | 4.8978E-11 |
| x^2 y^6 | 2.1343E-12 | 1.8891E-12 |
| x^2 y^7 | 1.6805E-14 | 1.4296E-14 |
| x^2 y^8 | -2.108E-16 | -1.8208E-16 |
| x^4 y^0 | -5.6849E-08 | -4.4554E-08 |
| x^4 y^1 | -6.4238E-09 | -5.9555E-09 |
| x^4 y^2 | -5.6738E-10 | -5.0895E-10 |
| x^4 y^3 | -2.6165E-12 | -8.0716E-13 |
| x^4 y^4 | 7.2873E-14 | 1.6545E-13 |
| x^4 y^5 |  | 1.588E-15 |
| x^4 y^6 |  | 9.5592E-18 |
| x^6 y^0 | -2.5268E-10 | -2.2981E-10 |
| x^6 y^1 | 1.0181E-12 | 1.4883E-12 |
| x^6 y^2 | 9.1058E-13 | 7.8201E-13 |
| x^6 y^3 | 5.1737E-14 | 4.0929E-14 |
| x^6 y^4 | 9.6273E-16 | 7.2709E-16 |
| x^8 y^0 | -1.3678E-13 | -7.9241E-14 |
| x^8 y^1 | 1.2162E-14 | 9.4327E-15 |
| x^8 y^2 | 4.1471E-16 | 3.1672E-16 |
| x^10 y^0 | 5.6633E-16 | 4.1321E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | y3 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -41.774 | -57.6 | 0 | 0 | decenter first |
| 6 | 0 | 41.774 | 57.6 | 0 | 0 | tilts first |
| 7 | 0 | -41.283 | -57.6 | 0 | 0 | decenter first |
| 9 | 0 | 41.283 | 57.6 | 0 | 0 | tilts first |
| 10 | 0 | -y3 | 0 | 0 | 0 | decenter first |
| 48 | 0 | 0 | tilt48 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| screen | distance of the sharpest picture from the last lens face | position 1, point at the height 12.96, beam with a numerical aperture of 0.12 | 4000 | mm | 130 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the F-number above is the one at the display, numerical aperture 0.12.
- Field: points of the display up to 12.96 mm in height (y) and 10.368 mm across (x).
- Misprint corrected: the term x^2 y^3 of the rear face of the plate is printed "1-1.4947E-08" and
  taken as -1.4947E-08. With the plus sign the beams at the edge are blurred up to 45 mm, with the
  minus sign 1.7 mm.
- Without tilt some rays from the lower edge of the display miss the plate in calculation, because
  the terms of the plate hold only near the used area.
- Positions 1 to 5 are the wide end with the screen tilted by 0, 10, 20, 30 and 40 degrees,
  positions 6 to 10 the tele end with the same tilts. The plate is shifted across the axis (y3) to
  match the tilt.
- The patent numbers its surfaces without the coordinate breaks. Patent surfaces 4 and 5 are the
  faces of the plate, here surfaces 5 and 8; patent surface 8 is here surface 11.
- The senses of the angles are not told. All choices were tried; only one gives sharp beams, and it
  does so in all three embodiments and at all tilts.
- Beams with a numerical aperture of 0.12 from five points of the display (0 and 12.96 in height, 0
  and 10.368 across) meet on the screen within 0.3, 0.2, 0.4, 1.0, 1.7, not traced, 0.3, 0.5, 1.0,
  1.7 mm (rms, worst point, positions 1 to 10) at 4000 mm distance. At large tilts most of this is a
  small common shift of the focus, as from the rounding of the angles to 0.1 degree.
- Tables 16 and 17 (local powers and angles of the plate) were compared and did not follow from the
  formulas in the text; the reason is not known.
- The table was read by an AI from the text of the patent and traced before it was taken.
